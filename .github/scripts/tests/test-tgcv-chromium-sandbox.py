from pathlib import Path
import subprocess
import tempfile
import os

# Run from the repository root after installing web dependencies.
source = Path('.github/scripts/tgcv-chromium-sandbox.sh').read_text()
harness = r'''
source "$FIXTURE/script"
stat() {
  if [[ "$1" == -c && "$2" == '%u %a' ]]; then
    local mode
    mode=$(command stat -c '%a' -- "${@: -1}")
    if [[ "$SCENARIO" == fallback_owner && "${@: -1}" == "$FIXTURE/opt" ]]; then
      printf '1001 %s\n' "$mode"
    else
      printf '0 %s\n' "$mode"
    fi
  else
    command stat "$@"
  fi
}
cat() {
  case "$1" in
    /sys/module/apparmor/parameters/enabled) echo Y ;;
    /proc/sys/kernel/apparmor_restrict_unprivileged_userns) echo 1 ;;
    *) command cat "$@" ;;
  esac
}
verify_digest() {
  [[ ! ( "$SCENARIO" == bad_archive && "$2" == */browser.zip ) &&
     ! ( "$SCENARIO" == bad_binary && "$2" == */chrome-headless-shell ) ]]
}
curl() {
  [[ "$SCENARIO" != download_failed ]] || return 22
  printf 'fixture' > "${@: -1}"
}
setpriv() {
  if [[ "$SCENARIO" == bad_version ]]; then echo 'Google Chrome for Testing 0'; else echo "Google Chrome for Testing $version"; fi
}
sudo() {
  shift
  case "$1" in
    /usr/bin/tee)
      if [[ "$SCENARIO" == partial_policy && "${@: -1}" == */profile ]]; then
        printf 'partial' > "${@: -1}"
        return 1
      fi
      "$@" ;;
    /usr/bin/sha256sum)
      command cat >/dev/null
      [[ "$SCENARIO" != bad_archive ]] ;;
    /usr/bin/unzip)
      [[ "$SCENARIO" != extract_failed ]] || return 1
      local directory=${@: -1}
      mkdir -p "$directory/$bundle"
      touch "$directory/$bundle/chrome-headless-shell"
      chmod 0755 "$directory/$bundle/chrome-headless-shell"
      if [[ "$SCENARIO" == unsafe ]]; then chmod g+w "$directory/$bundle/chrome-headless-shell"; fi
      if [[ "$SCENARIO" == symlink ]]; then ln -s /etc/passwd "$directory/$bundle/symlink"; fi
      ;;
    /usr/bin/cat)
      [[ "$SCENARIO" != unreadable ]] || return 1
      command cat "$FIXTURE/profiles" ;;
    /usr/sbin/apparmor_parser)
      local name
      name=$(basename "$(dirname "${@: -1}")")
      if [[ "$3" == -a ]]; then
        [[ "$SCENARIO" != parser_failed ]] || return 1
        printf '%s (%s)\n' "$name" "$(if [[ "$SCENARIO" == wrong_mode ]]; then echo enforce; else echo unconfined; fi)" > "$FIXTURE/profiles"
        if [[ "$SCENARIO" == signal ]]; then kill -TERM "$BASHPID"; fi
      else
        [[ "$SCENARIO" != remove_failed ]] || return 1
        if [[ "$SCENARIO" != retained ]]; then : > "$FIXTURE/profiles"; fi
      fi
      ;;
    *) "$@" ;;
  esac
}
case "$1" in
  prepare) prepare ;;
  cleanup) cleanup "$2" ;;
esac
'''
for scenario in ('normal','fallback_mode','fallback_owner','fallback_symlink','fallback_nested','no_parent','extract_failed','partial_policy',
                 'download_failed','bad_archive','bad_binary','bad_version',
                 'unsafe','symlink','parser_failed','wrong_mode','signal','unreadable','remove_failed','retained'):
    with tempfile.TemporaryDirectory(prefix='c02-fixture-') as name:
        d=Path(name)
        primary, secondary, third = d / 'opt', d / 'usr/lib', d / 'var/lib'
        for parent in (primary, secondary, third):
            parent.mkdir(parents=True)
        if scenario in ('fallback_mode', 'fallback_nested', 'no_parent'):
            primary.chmod(0o777)
        if scenario in ('fallback_nested', 'no_parent'):
            secondary.parent.chmod(0o777)
        if scenario == 'no_parent':
            third.chmod(0o777)
        if scenario == 'fallback_symlink':
            primary.rmdir()
            primary.symlink_to(secondary, target_is_directory=True)
        (d/'profiles').touch()
        (d/'output').touch()
        # The fixture redirects all staging into its temporary directory.
        staged_source = (
            source.replace('parents=(/opt /usr/local/lib /var/lib)', f'parents=({primary} {secondary} {third})')
            .replace('IFS=/ read -ra components <<< "${path#/}"', f'IFS=/ read -ra components <<< "${{path#{d}/}}"')
            .replace('  path=/\n', f'  path={d}\n')
            .replace('! -uid 0', f'! -uid {os.getuid()}')
        )
        (d / 'script').write_text(staged_source)
        (d/'harness').write_text(harness)
        env=dict(os.environ,FIXTURE=name,SCENARIO=scenario,GITHUB_OUTPUT=str(d/'output'))
        def call(*args, expected=0, settings=env):
            result=subprocess.run(['bash',str(d/'harness'),*args],cwd='web',env=settings,capture_output=True,text=True)
            assert (result.returncode==0) == (expected==0),(scenario,result)
            return result
        should_prepare=scenario in ('normal','fallback_mode','fallback_owner','fallback_symlink','fallback_nested','remove_failed','retained')
        result=call('prepare',expected=0 if should_prepare else 1)
        outputs=dict(line.split('=',1) for line in (d/'output').read_text().splitlines())
        assert ('executable' in outputs)==should_prepare,(scenario,outputs)
        if should_prepare:
            expected_parent = {
                'fallback_mode': secondary, 'fallback_owner': secondary, 'fallback_symlink': secondary,
                'fallback_nested': third,
            }.get(scenario, primary)
            assert Path(outputs['directory']).parent == expected_parent
        if should_prepare or scenario=='unreadable':
            directory=outputs['directory']
            if scenario in ('unreadable', 'remove_failed', 'retained'):
                call('cleanup',directory,expected=1)
                assert Path(directory).is_dir()
                if should_prepare:
                    assert (d/'profiles').read_text()
            call('cleanup',directory,settings=dict(env,SCENARIO='normal'))
            call('cleanup',directory,settings=dict(env,SCENARIO='normal'))
        call('cleanup','/opt/unrelated',expected=1)
        assert not list(d.glob('**/tgcv-chromium-*')) and not (d/'profiles').read_text(),(scenario,result)
        print('PASS',scenario)

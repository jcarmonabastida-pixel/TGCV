import fs from 'node:fs';
import { execFileSync } from 'node:child_process';

const git = (...args) => execFileSync('git', args, { encoding: 'utf8', stdio: ['ignore', 'pipe', 'ignore'] }).trim();
const requestPath = '.github/validation/tgcv-web-request-004.json';
let phase = 'G01';
try {
const event = JSON.parse(fs.readFileSync(process.env.GITHUB_EVENT_PATH, 'utf8'));
if (process.env.GITHUB_EVENT_NAME !== 'push' ||
    process.env.GITHUB_REF !== 'refs/heads/web/pt0-validation' ||
    event.created || event.deleted || event.forced ||
    event.after !== process.env.GITHUB_SHA ||
    process.env.GITHUB_RUN_ATTEMPT !== '1' ||
    !/^[a-f0-9]{40}$/.test(event.before ?? '')) {
  throw Error('G01: invalid activation');
}
if (git('rev-parse', 'HEAD') !== event.after ||
    git('rev-list', '--parents', '-n', '1', 'HEAD') !== event.after + ' ' + event.before ||
    git('diff', '--name-status', event.before, event.after) !== 'A\t' + requestPath) {
  throw Error('G01: expected one commit adding only the request');
}
fs.appendFileSync(process.env.GITHUB_OUTPUT, 'g01=PASS\n');
phase = 'G02';
const request = JSON.parse(fs.readFileSync(requestPath, 'utf8'));
const { request_id, candidate_branch, candidate_sha, mode } = request;
if (!request || typeof request !== 'object' || Array.isArray(request) || Object.keys(request).sort().join(',') !== 'candidate_branch,candidate_sha,mode,request_id' ||
    typeof request_id !== 'string' || request_id !== 'PT0-WEB-CI-004' ||
    candidate_branch !== 'strategy/tgcv-web-master' ||
    typeof candidate_sha !== 'string' || !/^[a-f0-9]{40}$/.test(candidate_sha) ||
    mode !== 'preflight') {
  throw Error('G02: invalid request or scope');
}
const remote = git('ls-remote', '--exit-code',
  'https://github.com/jcarmonabastida-pixel/TGCV.git', 'refs/heads/' + candidate_branch);
if (remote !== candidate_sha + '\trefs/heads/' + candidate_branch) {
  throw Error('G02: candidate ref mismatch');
}
// The versioned request is not proof of human authorization.
// The approved execution record must be verified before the triggering commit.
fs.appendFileSync(process.env.GITHUB_OUTPUT,
  'g02=PASS\nsha=' + candidate_sha + '\nmode=' + mode + '\nrequest_id=' + request_id + '\n');

} catch {
  fs.appendFileSync(process.env.GITHUB_OUTPUT, phase.toLowerCase() + '=FAIL\n');
  console.error(phase + ': admission rejected; inspect authorized request and Git references');
  process.exitCode = 1;
}

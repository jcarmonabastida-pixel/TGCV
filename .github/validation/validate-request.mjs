import fs from 'node:fs';
import { execFileSync } from 'node:child_process';
const request = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const { request_id, candidate_branch, candidate_sha, mode } = request;
if (Object.keys(request).sort().join(',') !== 'candidate_branch,candidate_sha,mode,request_id' ||
    !/^PT0-WEB-CI-[0-9]+$/.test(request_id) ||
    candidate_branch !== 'strategy/tgcv-web-master' ||
    !/^[a-f0-9]{40}$/.test(candidate_sha) ||
    !['preflight','technical','browser','full'].includes(mode)) throw Error('Invalid request');
if (process.env.GITHUB_EVENT_NAME !== 'push' || process.env.GITHUB_REF !== 'refs/heads/web/pt0-validation') throw Error('Invalid trigger');
const remote = execFileSync('git',['ls-remote','--exit-code','https://github.com/jcarmonabastida-pixel/TGCV.git','refs/heads/'+candidate_branch],{encoding:'utf8'}).trim().split(/\s+/)[0];
if (remote !== candidate_sha) throw Error('Candidate ref mismatch');
if (mode !== 'preflight') throw Error('PT0 execution gate: only preflight authorized');
fs.appendFileSync(process.env.GITHUB_OUTPUT, 'sha='+candidate_sha+'\nmode='+mode+'\nrequest_id='+request_id+'\n');

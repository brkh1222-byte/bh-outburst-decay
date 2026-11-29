# Record of the freeze of the extended test

- Freeze commit (plan, inputs, code): `a3f88ab97c4648d4718a7ec088f2ce2c8c00d3d8`, committed 2026-11-29T07:53:14Z and pushed to
  `origin/research-plan` (github.com/brkh1222-byte/bh-outburst-decay) before the test was run.
- Fingerprints at that commit: `results/analysis_plan_extended_v1.sha256` (written 2026-11-29T07:53:13Z).
- The test (`python -m src.extended_test --run`) was run after the push; its log is `results/extended/extended_run.log`
  and its output `results/extended/extended_results.json`. Check: `git log --format='%H %cI' -- results/extended/extended_results.json`
  shows a later commit than the freeze.
- To verify the inputs: `git checkout a3f88ab -- . && shasum -a 256 -c results/analysis_plan_extended_v1.sha256`
  (the last line of that file is a timestamp, which shasum reports as improperly formatted).
- Post hoc additions after the test (labelled as such in the results file and the paper): leave-one-system-out for
  the neutron-star sample (key `POSTHOC_NS_leave_one_out`).
- Known weakness of the freeze: the push is the only external timestamp; GitHub commit times are set by the client,
  but the push time is recorded by GitHub (repository activity log / events API).
- Added 2026-11-29 (after the simulated review): GitHub's repository activity log (`gh api repos/brkh1222-byte/bh-outburst-decay/activity`)
  records the push of `a3f88ab` at 2026-11-29T07:53:18Z and the push of the result commit `0844dd7` at 07:59:15Z. These times are set
  by GitHub's servers, not by the client. A copy of the log as returned on 2026-11-29 is `results/extended/github_activity_log.tsv`
  (columns: time, type, ref, before, after, actor). The copy itself proves nothing; the live log is the evidence, for as long as GitHub keeps it.

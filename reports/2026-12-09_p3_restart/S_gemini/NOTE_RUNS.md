# Which output is the survey

- The first launch (11:02, agy PID 85062) kept running after its shell returned, because setsid detached it. Claude renamed its still-open output file to `run0_empty_gemini_out.md` at 11:04 thinking it had exited. agy kept writing into the renamed file and finished at 11:24 with the full survey (about 170 KB). **That file is the survey; copied to `gemini_out.md` at 11:31.**
- `attempt1_*` is a duplicate second run started by `run.sh` at 11:04, stopped by Claude (PIDs 86323/86324) at 11:31 before it printed anything. Empty files kept.

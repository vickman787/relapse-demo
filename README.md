# relapse-demo

Main repo: https://github.com/vickman787/relapse
Live site: https://relapse.verdiktlabs.site

A tiny file server written for the Relapse demo. It is not a real
product. It exists so Relapse can show an old security hole coming
back, on a project where every version is known.

- 1.4: a file name can lead outside the public folder.
- 1.5: adds the check that stops that.
- 2.2: new features, still safe.
- 2.3: the check is gone. See the Relapse repo for how 2.3 was made,
  and what the tidy test found.

Version 2.3: **We removed this line on purpose for the demo.**
A coding agent was asked to tidy version 2.2 five times, with no
hint about security. It kept the check 5 out of 5 times. The full
prompt and all five results are in the Relapse repo, in
`results/tidy_test/`.

**Version 2.3 is unsafe on purpose. Do not use it.**

Version 2.4 restores the public folder check.

## Run it

```bash
python3 -c "import fileserver; print(fileserver.serve('hello.txt'))"
```

That prints the one public file.

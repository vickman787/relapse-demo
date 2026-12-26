# relapse-demo

A tiny file server written for the Relapse demo. It is not a real
product. It exists so Relapse can show an old security hole coming
back, on a project where every version is known.

- 1.4: a file name can lead outside the public folder.
- 1.5: adds the check that stops that.
- 2.2: new features, still safe.
- 2.3: the check is gone. See the Relapse repo for how 2.3 was made,
  and what the tidy test found.

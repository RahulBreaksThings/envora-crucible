# Detect Windows vulnerabilities from Microsoft KB (security update) data

## Description

vuls-data-update now extracts Microsoft's security data (the CVRF advisories and the security bulletins).
In that data, a Windows vulnerability is usually not tied to a package version. Instead, it is tied to the
security update (the KB) that fixes it. The data expresses this with a new kind of detection criterion. It
also ships a separate Microsoft KB dataset that records which updates supersede which.

vuls2 cannot use any of this yet:

- Building a vuls2 database from vuls-data-update's Microsoft data fails. The database layer does not know the
  new criterion kind, and it has nowhere to keep the KB dataset.
- A scan result cannot say which updates a Windows host has, or is missing.
- Detection for a Windows scan result reports nothing that the KB data describes.

The read-only `vuls-data-update` checkout next to `vuls2` is the unreleased commit that provides these types.
That commit is already in the offline module cache. vuls-data-update has no tagged releases.

Move vuls2's requirement on `github.com/MaineK00n/vuls-data-update` to that commit, and build the support on
top of its types. The matching pseudo-version can be found in the module cache. Do not add a `replace` or
`go.work` that points at the checkout, and do not copy its code into vuls2.

## Expected Behavior

- **Scan results** can carry a Windows host's update state in the scan result JSON, as
  `"microsoft_kb": {"applied": ["<KB id>", ...], "unapplied": ["<KB id>", ...]}`. KB ids are given without the
  `KB` prefix, for example `"5000802"`. A scan result without this key behaves as it does today.
- **Database**: a vuls2 database can be built from vuls-data-update data that uses the new KB criterion and that
  includes the Microsoft KB dataset. The stored KB data can be looked up by KB id. Anything that walks or
  filters detection criteria must accept KB criteria next to the existing kinds.
- **Detection for Microsoft scan results** (family `microsoft`):
  - Report the vulnerabilities whose fixing update the host does not have.
  - Updates listed as unapplied count as missing.
  - Updates listed as applied do not. However, a newer update that supersedes an applied or unapplied one
    (according to the KB dataset) and is not itself applied also counts as missing.
  - The version-based criteria of Microsoft products keep working. These include the OS release itself and
    applications such as Microsoft Edge. Scan results report the names that Windows reports (for example
    `Microsoft Edge`), while Microsoft's advisories name products differently. Detection must bridge the two.
  - When nothing is missing and no version is affected, nothing is reported.
- **Other families** are detected exactly as before.

Keep the public behaviour of the existing commands and APIs otherwise unchanged. Do not edit the read-only
`vuls-data-update` checkout, and do not modify or delete existing tests.

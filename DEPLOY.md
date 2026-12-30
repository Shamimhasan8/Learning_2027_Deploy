# Publish the workbook from GitHub

The repository is ready for a GitHub Pages download page. Visitors receive a blank copy. No data is sent back. The two editions use the same formulas. GitHub does not run Excel or store responses for learners.

## Publish

1. Create an empty GitHub repository such as learning-2027. Choose public visibility only if you intend to share the course publicly. Check that your account supports Pages for the chosen visibility.
2. Extract the ZIP. The folder with README.md is the repository root. Upload its contents, including docs, to the main branch. Do not upload the ZIP alone or add an extra enclosing folder. To include hidden files and the optional continuous integration checks, use Git from the extracted folder as shown below.
3. In the repository open Settings, then Pages. Under Build and deployment choose Deploy from a branch. Select main and /docs. Save.
4. Wait for the Pages deployment to succeed in Actions. Open Visit site under Pages. Test both download links in a private window. The default project address usually follows https://OWNER.github.io/learning-2027/ with OWNER replaced by your GitHub username.
5. In a disposable copy, check that Plan shows 312 sessions and 468 hours. On Daily set C6 to Done. Plan should show one completed session and W01-D02 in C24. Change C6 to Retry. The next session should return to W01-D01. Never publish a filled workbook.

For a new empty repository, replace OWNER and the repository name before running these commands.

```sh
git init -b main
git add .
git status --short
git commit -m "Add 2027 course and Excel downloads"
git remote add origin https://github.com/OWNER/learning-2027.git
git push -u origin main
```

For an existing repository, copy into a clean branch and review the changes first. Avoid overwriting an existing Pages site. If you only need downloads, you can skip Pages and use the download button on the workbook file in GitHub.

## Optional desktop navigation

The XLSM workbook is a valid macro-enabled container with no embedded VBA. Its formulas work without macros. The standard XLSX is the preferred phone edition. Neither version automatically syncs progress with GitHub.

If you want a manual NextLesson command, use a private copy in desktop Excel. Review [StudyNavigation.bas](StudyNavigation.bas) first. Open the Visual Basic editor, select the private workbook project and use File, Import File to import the module. Save as XLSM. Run NextLesson from the Macros dialog. It selects the first Daily row whose status is not Done. It does not write cells or use the network. Follow your organization's macro policy. If VBA is unavailable use Plan C24 instead.

## Rebuild and check

Use the empty root XLSX as the master. Keep all personal copies outside the repository. Run the following from the repository root with Python 3.11+ and Node.js 22+.

```sh
python3 tests/check.py
python3 package_excel.py
python3 package_excel.py --check
```

The packager generates the two public Excel downloads. It updates the OOXML workbook type while retaining the existing cell data and workbook settings. It does not import VBA. Rebuilding replaces both files in docs. Commit the two updated downloads together. The supplied check workflow verifies the committed files. Publishing is handled separately by the Pages branch setting.

[GitHub Pages settings](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site) / [Microsoft mobile formats](https://support.microsoft.com/en-us/excel/why-can-t-i-open-my-excel-file) / [Excel for the web and VBA](https://support.microsoft.com/en-us/excel/work-with-vba-macros-in-excel-for-the-web)

# Profile setup

The profile repository is `rathorkrish/rathorkrish`. Its public root `README.md` appears on the GitHub profile.

## Publish and automate

1. Keep the repository public and the README on the default branch.
2. In Settings → Actions → General, allow the required actions. Under Workflow permissions, allow read and write permissions if the repository or organization policy requires it. The workflow requests `contents: write`.
3. Open Actions → Update 3D contribution calendar → Run workflow. Select the default branch and run it.
4. Check the run log and the generated `profile-3d-contrib/` files. The workflow runs daily at 18:00 UTC (23:30 India time). GitHub schedules can be delayed.
5. The workflow uses the automatically supplied GITHUB_TOKEN. No personal access token is required for public contribution data. Branch protection or organization policies can prevent the bot from pushing.

## Edit the profile

- Change the introduction, project descriptions and links in `README.md`.
- Edit `assets/cyber-header.svg` to change the banner. Its SVG animation may be reduced or disabled by some viewers.
- Add the verified UniversCyberNexus repository URL and any confirmed social links when available.
- Statistics, streak and trophy images rely on external hosted services and may be temporarily unavailable. Their documentation is linked below.

## References

- https://github.com/yoshi389111/github-profile-3d-contrib
- https://github.com/anuraghazra/github-readme-stats
- https://github.com/DenverCoder1/github-readme-streak-stats
- https://github.com/ryo-ma/github-profile-trophy

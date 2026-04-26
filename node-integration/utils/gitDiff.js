import simpleGit from "simple-git";

export async function getStagedDiff() {
  const git = simpleGit();
  const diff = await git.diff(["--cached"]);
  return diff;
}
# LeetCode Submissions

Automated archive of accepted [LeetCode](https://leetcode.com/) solutions, synced daily via GitHub Actions using [`joshcai/leetcode-sync`](https://github.com/joshcai/leetcode-sync).

## Repository Structure

Each synced problem is stored in its own directory at the repository root:

```text
<question-number>-<problem-slug>/
├── README.md        # Problem description
└── solution.<ext>   # Latest accepted solution
```

## Setup & Maintenance

### 1. Required GitHub Secrets

Add or refresh the following secrets in **[Settings → Secrets and variables → Actions](https://github.com/alilakkadghat/LeetCode-submissions/settings/secrets/actions)**:

| Secret Name | Source Cookie (`https://leetcode.com`) |
| --- | --- |
| `LEETCODE_CSRF_TOKEN` | `csrftoken` |
| `LEETCODE_SESSION` | `LEETCODE_SESSION` |

**How to get your cookies:**
1. Log in to [leetcode.com](https://leetcode.com/).
2. Right-click anywhere on the page → **Inspect** → open the **Network** tab (or **Application** → **Cookies** → `https://leetcode.com`).
3. Refresh the page, select a request to `https://leetcode.com`, and copy the `csrftoken` and `LEETCODE_SESSION` values from the `cookie` request header (or from the Cookies table).
4. If syncing ever fails with `401`/`403`, your LeetCode session expired—update both secrets with fresh cookie values.

### 2. Workflow Permissions

The workflow declares `permissions: contents: write`. Also verify under **[Settings → Actions → General → Workflow permissions](https://github.com/alilakkadghat/LeetCode-submissions/settings/actions)** that **Read and write permissions** is enabled if repository policy restricts workflow token elevation.

### 3. Running the Sync

- **Automatic:** Runs daily at `00:00 UTC`.
- **Manual:** Go to the **[Actions](https://github.com/alilakkadghat/LeetCode-submissions/actions)** tab → select **Sync LeetCode** → click **Run workflow**.

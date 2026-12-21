# CS-117 Open-Ended Lab: Campus Computer Lab Help Desk

**Name:** Manahil Umair  **Roll no:** 587544  **Repository:** https://github.com/manaaahill/HelpDesk

## 1. Design and why I chose it
I made a one-page help desk with a title, a short description and numbered reporting steps. A simple layout is quick to read, and a separate `style.css` keeps the styling apart from the content. It runs locally with `python -m http.server 8000`.

The backup estimator uses a loop to add file sizes, rejects invalid values, and reports whether the backup fits and how long it takes. My own feature is a warning when less than 10% of the available space would remain.

**Git:** I made separate commits for the page, the data and the program. I built the warning on the `low-space-warning` branch, opened a Pull Request, got a classmate's comment and merged it.

## 2. Browser requests
**200 (success):**

![200 request](200.png)

**404 (missing resource):**

![404 request](404.png)

`style.css` returned 200 because the server found it. `missing.png` returned 404 because that file does not exist. I caused this on purpose. The server is not down: it received the request and replied, and it still served the other files.

## 3. Data cleaning and query results
| Problem | Decision |
|---|---|
| Extra spaces | Removed them |
| Mixed capitals | Used one style, e.g. Desktop, Laptop, Active |
| D203 repeated | Kept one row, as both describe the same printer in Lab A |
| Missing status in second D203 row | Removed that row and kept the status Repair from the complete row |

| Question | Query | Result |
|---|---|---|
| Which devices need repair? | `SELECT * FROM devices WHERE status='Repair';` | D203, D206 |
| How many devices per status? | `SELECT status, COUNT(*) FROM devices GROUP BY status;` | Active 3, Repair 2, Spare 1 |
| Which devices are spare? | `SELECT * FROM devices WHERE status='Spare';` | D205 |

![Query 1](query1.png)

![Query 2](query2.png)

![Query 3](query3.png)

## 4. Program test cases
| Input | Predicted result | Actual result |
|---|---|---|
| Normal: 2 files (100, 200 MB), 1 GB, 10 Mbps | 300 MB, 240 s, fits | 300.00 MB, 240.00 s, fits |
| Invalid: number of files = -3 | Rejected, asks again | Rejected, asked again |
| Low space: 1 file (950 MB), 1 GB, 10 Mbps | 760 s, fits, warning | 950.00 MB, 760.00 s, fits, warning shown |

## 5. Cloud and virtual machine plan
| Item | Where | Service model |
|---|---|---|
| Working records and Python program | Local computer | Not hosted |
| Backup copy of records | Google Drive | SaaS |
| Code repository | GitHub | SaaS |
| Linux practice | VirtualBox VM on a lab PC | Not hosted |

| Risk | How to reduce it |
|---|---|
| Wrong person sees the file | Give view-only access and remove it after use |
| File deleted by mistake | Keep both a local and a cloud copy |
| Linux experiment breaks the VM | Take a snapshot first |

**Sharing test (fictional data):**

![View-only access](shared.png)

![Access removed](removed.png)

## 6. Problem, solution, limitations and improvement
**Problem:** When I added the low-space warning, I got `SyntaxError: invalid syntax` because the new `if` statement was on the same line as a `print` statement.

**Solution:** I moved the `if` statement to a new line with no spaces before it, saved the file and tested it again. The warning then worked.

**Limitations:**
- The web page only gives instructions; students cannot submit a report through it.
- The backup time is an estimate that assumes a constant speed.
- The database does not update automatically when the lab records change.
- The page runs on a local server, so it is not available online.

**Improvement:** Add an online form so students can submit problem reports directly from the page.

## Optional challenge: page does not open on a classmate's computer
1. **Connection:** check both computers are on the same network.
2. **IP address:** find the server computer's IP with `ipconfig`. `localhost` would point to the classmate's own computer.
3. **Server:** check `python -m http.server 8000` is still running and the firewall allows it.
4. **HTTP status:** open `http://SERVER_IP:8000` and check the status in the Network panel.

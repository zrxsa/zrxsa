<p align="center">
  <img src="./assets/banner.svg" alt="zrx - Rust Systems and Windows Desktop Developer" width="100%" />
</p>

<p align="center">
  <a href="https://github.com/gelenmedya/rustyfiles/pulls?q=is%3Apr+is%3Amerged+author%3Azrxsa">
    <img src="https://img.shields.io/github/issues-search/gelenmedya/rustyfiles?query=is%3Apr%20is%3Amerged%20author%3Azrxsa&label=rustyfiles%20Merged%20PRs&style=for-the-badge&logo=rust&logoColor=F97316&color=F97316&labelColor=0D1117" alt="rustyfiles Merged PRs" />
  </a>
  <a href="https://github.com/gelenmedya/rustyfiles/pulls?q=is%3Apr+is%3Aopen+author%3Azrxsa">
    <img src="https://img.shields.io/github/issues-search/gelenmedya/rustyfiles?query=is%3Apr%20is%3Aopen%20author%3Azrxsa&label=Active%20PRs&style=for-the-badge&logo=github&logoColor=38BDF8&color=38BDF8&labelColor=0D1117" alt="Active PRs" />
  </a>
  <a href="https://github.com/zrxsa?tab=repositories">
    <img src="https://img.shields.io/github/stars/zrxsa?affiliations=OWNER&style=for-the-badge&logo=github&logoColor=FACC15&label=Stars&color=818CF8&labelColor=0D1117" alt="GitHub Stars" />
  </a>
  <a href="https://github.com/zrxsa?tab=followers">
    <img src="https://img.shields.io/github/followers/zrxsa?style=for-the-badge&logo=github&logoColor=E2E8F0&label=Followers&color=22C55E&labelColor=0D1117" alt="Followers" />
  </a>
</p>

---

### About

Computer & Network Engineering student and systems-oriented developer working primarily in **Rust**, **JavaScript (Node.js)**, and **Python** on Windows.

- **Systems & Desktop Engineering:** Working on Win32 windowing, DWM / DirectComposition glass surfaces, shell and tray host internals, GPU-accelerated UI (`GPUI`, `egui`/`wgpu`), RTL localization, and performance profiling, benchmarking, and eliminating UI-thread and Win32 overhead.
- **Open-Source Contributor:** Active contributor to [**rustyfiles**](https://github.com/gelenmedya/rustyfiles), shipping focused, unit-tested fixes and measurable performance improvements across shell/tray lifecycle, preview pane, DirectLook, drag-and-drop, input handling, and hot-path rendering.
- **Automation & Security Tooling:** Building low-latency Discord anti-nuke protection bots in Rust (`twilight-rs` + `Tokio`), interactive web-backed Discord systems (`discord.js v14`), and Windows dedicated server controllers.

---

### Open-Source Contributions: [`gelenmedya/rustyfiles`](https://github.com/gelenmedya/rustyfiles)

<!-- RUSTYFILES_STATS:START -->
**60 merged PRs (1 open)** | **Top #12 contributor** on `main` (**65 commits**, **8,722++ / 928--** lines changed)
<!-- RUSTYFILES_STATS:END -->

| Area | Highlights |
|---|---|
| **Performance & Profiling** | Completed a 100-item performance audit on `main` (`40696778`) covering UI-thread blocking, per-frame work, Win32/OS call overhead, and GPU/memory leaks, and landed benchmarked speed PRs across multiple waves: fixed date probe in `auto_cols` (`#5527`), `navtree` trimming & batched deletes (`#5528`), RTL wrap & line cache (`#5529`), `trayhost` mirror-tick checks (`#5530`), early folder search matching (`#5531`), `keylayer` probe caching (`#5532`), calendar additional clocks/TZ cache (`#5813`), plain-dock glass backoff (`#5843`), dock edge-box double-transform removal (`#5844`), on-demand adaptive tone timer (`#5845`), selection summary cache (`#5846`), dock sprite-atlas icon eviction (`#5847`), off-UI-thread drag/pin folder checks (`#5848`), new-tab/startup folder probes (`#5849`), bookmarks I/O (`#5850`), and thin-dock idle polling (`#5851`). |
| **Win32 Shell, Notifications & Windowing** | Eliminated tray-host startup races with Explorer (`#4210`), synchronous `WM_SIZE`/`WM_MOVE` `RefCell` borrow faults (`#4765`), noisy DirectComposition fallback logs (`#4766`), Synology Drive `StorageProviderState` sync-status fallback (`#6512`), stuck dock magnification on click-away (`#6513`), toast protocol & out-of-process COM `CustomActivator` handling (`#6514`), and direct `.url` shortcut icon extraction without shell borders (`#6515`). |
| **Preview Pane & DirectLook** | Fixed minimized document preview overlays (`#4773`), clipped scrolled-off previews with per-file scroll reset (`#4777`), focus/blur recovery after auto-close (`#4477`), and raising covered/minimized previews with Space (`#4772`). |
| **UX, Drag-and-Drop & Input** | Scoped spring-loaded folders per view slot (`#4781`), suppressed convert ring over folder targets (`#4782`), bound hardware browser Back/Forward keys (`#4783`), and enabled opt-in Arabic, Hebrew, and Persian beta UI (`#4473`). |

<!-- RUSTYFILES_PRS:START -->
<details>
<summary><b>View all 60 merged Pull Requests on gelenmedya/rustyfiles</b></summary>
<br />

| PR | Title | Area |
|---|---|---|
| [#7322](https://github.com/gelenmedya/rustyfiles/pull/7322) | Load CSV DirectLook viewer off the UI thread | Performance / DirectLook |
| [#7321](https://github.com/gelenmedya/rustyfiles/pull/7321) | Load image dimensions and info card metadata off the UI thread | Performance |
| [#7320](https://github.com/gelenmedya/rustyfiles/pull/7320) | Load email, font and hex DirectLook viewers off the UI thread | Performance / DirectLook |
| [#6537](https://github.com/gelenmedya/rustyfiles/pull/6537) | Cache clipboard paste availability by sequence number and format IDs | Performance / Clipboard |
| [#6536](https://github.com/gelenmedya/rustyfiles/pull/6536) | Cache collected Settings search metadata across unchanged renders | Performance / Settings |
| [#6535](https://github.com/gelenmedya/rustyfiles/pull/6535) | Hash only replaced selected entries during folder watcher patches | Performance / Folder View |
| [#6534](https://github.com/gelenmedya/rustyfiles/pull/6534) | Pause 350 ms dock input-language polling when hidden or fullscreen | Performance / Dock |
| [#6533](https://github.com/gelenmedya/rustyfiles/pull/6533) | Cache add-on install, extension, and browser checks off the UI thread | Performance / Add-ons |
| [#6527](https://github.com/gelenmedya/rustyfiles/pull/6527) | Move the dock's 5-second settings file stat off the UI thread | Performance / Dock |
| [#6526](https://github.com/gelenmedya/rustyfiles/pull/6526) | Run the 800 ms renderer badge poller only while show_perf_info is on | Performance / Workspace |
| [#6525](https://github.com/gelenmedya/rustyfiles/pull/6525) | Check archive names in the command bar without opening selected files | Performance / Command Bar |
| [#6524](https://github.com/gelenmedya/rustyfiles/pull/6524) | Share bookmarks via Arc and avoid per-frame clones on the bookmarks bar | Performance / Bookmarks |
| [#6523](https://github.com/gelenmedya/rustyfiles/pull/6523) | Read cached theme_installed set in theme_card instead of statting disk | Performance / Add-ons |
| [#6515](https://github.com/gelenmedya/rustyfiles/pull/6515) | Load local .url shortcut icons directly to avoid shell borders | Desktop / Icons |
| [#6514](https://github.com/gelenmedya/rustyfiles/pull/6514) | Clicking a notification runs its own protocol or COM activation | Dock / Notifications |
| [#6513](https://github.com/gelenmedya/rustyfiles/pull/6513) | Collapse stuck dock magnification when leaving to another window | Dock / Win32 |
| [#6512](https://github.com/gelenmedya/rustyfiles/pull/6512) | Sync status falls back to StorageProviderState for cloud folders | Cloud Sync / COM |
| [#5851](https://github.com/gelenmedya/rustyfiles/pull/5851) | Stop thin dock cursor polling when hover growth is disabled | Performance / Dock |
| [#5850](https://github.com/gelenmedya/rustyfiles/pull/5850) | Move bookmarks disk I/O, shell open, and import off the UI thread | Performance / Bookmarks |
| [#5849](https://github.com/gelenmedya/rustyfiles/pull/5849) | Move new-tab and startup folder checks off the UI thread | Performance / Workspace |
| [#5848](https://github.com/gelenmedya/rustyfiles/pull/5848) | Move sidebar drag folder probes and pin drop checks off the UI thread | Performance / Drag & Drop |
| [#5847](https://github.com/gelenmedya/rustyfiles/pull/5847) | Retire evicted dock panel icons from the sprite atlas | Performance / GPU Atlas |
| [#5846](https://github.com/gelenmedya/rustyfiles/pull/5846) | Cache selection summary and duration key across steady frames | Performance / Folder View |
| [#5845](https://github.com/gelenmedya/rustyfiles/pull/5845) | Run dock adaptive tone timer only while adaptive tone is enabled | Performance / Dock |
| [#5844](https://github.com/gelenmedya/rustyfiles/pull/5844) | Avoid transforming dock edge hit boxes twice per frame | Performance / Dock |
| [#5843](https://github.com/gelenmedya/rustyfiles/pull/5843) | Treat plain-mode dock islands as settled so glass polling backs off | Performance / Dock |
| [#5813](https://github.com/gelenmedya/rustyfiles/pull/5813) | Cache additional clocks and time zone lookups in the calendar | Performance / Dock Clock |
| [#5532](https://github.com/gelenmedya/rustyfiles/pull/5532) | Keylayer skips repeated foreground lookups and idle background probes | Performance / `winkey` |
| [#5531](https://github.com/gelenmedya/rustyfiles/pull/5531) | Folder search matches names before building entries and stops early | Performance / Search |
| [#5530](https://github.com/gelenmedya/rustyfiles/pull/5530) | Tray host checks for Explorer only on mirror ticks | Performance / Tray Host |
| [#5529](https://github.com/gelenmedya/rustyfiles/pull/5529) | RTL text wraps long words faster and caches plain-text lines | Performance / `rf-ui` |
| [#5528](https://github.com/gelenmedya/rustyfiles/pull/5528) | NavTree frees trimmed node buffers and batches child removals | Performance / `rf-core` |
| [#5527](https://github.com/gelenmedya/rustyfiles/pull/5527) | Details view keeps a fixed date probe across frames | Performance / Details View |
| [#5066](https://github.com/gelenmedya/rustyfiles/pull/5066) | Deleting a focused item keeps the cursor at its row | Folder View / UX |
| [#5065](https://github.com/gelenmedya/rustyfiles/pull/5065) | Taskbar hide fight budget can trigger on the 1-second timer | Win32 / Taskbar |
| [#5063](https://github.com/gelenmedya/rustyfiles/pull/5063) | Dock glass recovers after the monitor wakes | Dock / `rf-glass` |
| [#5056](https://github.com/gelenmedya/rustyfiles/pull/5056) | Open Settings search results via ms-settings URIs | Settings / Shell |
| [#5002](https://github.com/gelenmedya/rustyfiles/pull/5002) | Sidebar icon rail and hover-expanded sidebar stay in scroll sync | Sidebar / UI |
| [#4999](https://github.com/gelenmedya/rustyfiles/pull/4999) | Recycle Bin item delete retries with elevation when access is denied | File Ops / Elevation |
| [#4993](https://github.com/gelenmedya/rustyfiles/pull/4993) | F5 refreshes image thumbnails and keys include file size | Thumbnails / Cache |
| [#4988](https://github.com/gelenmedya/rustyfiles/pull/4988) | Cancelling a stalled virtual clipboard paste closes the partial file | Clipboard / Win32 |
| [#4986](https://github.com/gelenmedya/rustyfiles/pull/4986) | Keep custom tab names across session restore and dual-pane switches | Workspace / Tabs |
| [#4979](https://github.com/gelenmedya/rustyfiles/pull/4979) | Shell guard enforces single instance and ignores AnotherHost exits | Shell Guard |
| [#4975](https://github.com/gelenmedya/rustyfiles/pull/4975) | Dock reloads rustyfiles app icon when chosen in Settings | Dock / Icons |
| [#4960](https://github.com/gelenmedya/rustyfiles/pull/4960) | Keep hidden tray host window hidden and give it a default arrow cursor | Shell / Tray Host |
| [#4955](https://github.com/gelenmedya/rustyfiles/pull/4955) | FrameRust is recognised as a live wallpaper app | Desktop / Wallpaper |
| [#4944](https://github.com/gelenmedya/rustyfiles/pull/4944) | Dock restores minimized Delphi TApplication windows via SC_RESTORE | Dock / Win32 |
| [#4939](https://github.com/gelenmedya/rustyfiles/pull/4939) | Desktop cover reloads wallpaper when its file is rewritten in place | Desktop / Wallpaper |
| [#4935](https://github.com/gelenmedya/rustyfiles/pull/4935) | Horizontal scroll in Columns view no longer scrolls columns vertically | Columns View / Input |
| [#4783](https://github.com/gelenmedya/rustyfiles/pull/4783) | Browser Back and Forward keys navigate folder history | Input / Actions |
| [#4782](https://github.com/gelenmedya/rustyfiles/pull/4782) | Drag convert ring stays closed while resting over a folder or program | Drag & Drop |
| [#4781](https://github.com/gelenmedya/rustyfiles/pull/4781) | Spring-loaded folders stop flickering when shown in multiple places | Drag & Drop |
| [#4777](https://github.com/gelenmedya/rustyfiles/pull/4777) | Preview pane hides scrolled-off previews and resets scroll per file | Preview Pane |
| [#4773](https://github.com/gelenmedya/rustyfiles/pull/4773) | Preview pane hides document previews when the window is minimized | Preview / Win32 |
| [#4772](https://github.com/gelenmedya/rustyfiles/pull/4772) | Space raises a covered or minimized DirectLook preview from the file list | DirectLook |
| [#4766](https://github.com/gelenmedya/rustyfiles/pull/4766) | Glass drops closed windows quietly instead of logging fallback errors | `rf-glass` / DComp |
| [#4765](https://github.com/gelenmedya/rustyfiles/pull/4765) | Hiding a closing window no longer logs RefCell borrow errors | Win32 / `rf-win` |
| [#4477](https://github.com/gelenmedya/rustyfiles/pull/4477) | DirectLook takes focus and closes on blur after an automatic close | DirectLook |
| [#4473](https://github.com/gelenmedya/rustyfiles/pull/4473) | Arabic, Hebrew and Persian can be picked in Settings as beta | i18n / RTL |
| [#4210](https://github.com/gelenmedya/rustyfiles/pull/4210) | Wait for Explorer's taskbar before starting the tray host | Shell / Tray Host |

</details>
<!-- RUSTYFILES_PRS:END -->

---

### Featured Projects

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/gelenmedya/rustyfiles"><b>gelenmedya/rustyfiles</b></a> <sub>(Contributor)</sub><br />
      <sub>Fast Rust file manager &amp; Windows desktop shell replacement. Active contributor across Win32, DirectComposition, previews, RTL, and performance profiling.</sub><br /><br />
      <img src="https://img.shields.io/badge/Rust-0D1117?style=flat-square&logo=rust&logoColor=F97316" alt="Rust" />
      <img src="https://img.shields.io/badge/Win32%20%2F%20DWM-0D1117?style=flat-square&logo=windows&logoColor=38BDF8" alt="Win32 / DWM" />
      <img src="https://img.shields.io/badge/GPUI-0D1117?style=flat-square&logo=rust&logoColor=C084FC" alt="GPUI" />
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/zrxsa/hypertask"><b>zrxsa/hypertask</b></a><br />
      <sub>Windows task manager written in Rust with Process Wait Chain Traversal (showing why a process is waiting), active camera and microphone process detection (Sensors / Inspector), and live process usage comparison against a pinned baseline snapshot.</sub><br /><br />
      <img src="https://img.shields.io/badge/Rust-0D1117?style=flat-square&logo=rust&logoColor=F97316" alt="Rust" />
      <img src="https://img.shields.io/badge/Win32%20%2F%20WCT-0D1117?style=flat-square&logo=windows&logoColor=38BDF8" alt="Win32 / WCT" />
      <img src="https://img.shields.io/badge/Sensors%20%2F%20Telemetry-0D1117?style=flat-square&logo=speedtest&logoColor=22C55E" alt="Sensors / Telemetry" />
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/zrxsa/zrx-protection-bot"><b>zrx-protection-bot</b></a><br />
      <sub>High-performance Discord Anti-Nuke &amp; Server Protection Bot built in Rust for instant threat detection and mitigation.</sub><br /><br />
      <img src="https://img.shields.io/badge/Rust-0D1117?style=flat-square&logo=rust&logoColor=F97316" alt="Rust" />
      <img src="https://img.shields.io/badge/twilight--rs-0D1117?style=flat-square&logo=discord&logoColor=818CF8" alt="twilight-rs" />
      <img src="https://img.shields.io/badge/Tokio-0D1117?style=flat-square&logo=rust&logoColor=38BDF8" alt="Tokio" />
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/zrxsa/java-server-manager"><b>java-server-manager</b></a><br />
      <sub>Native Windows desktop manager for Java servers built with GPU-accelerated Rust UI, live resource telemetry, and Discord webhooks.</sub><br /><br />
      <img src="https://img.shields.io/badge/Rust-0D1117?style=flat-square&logo=rust&logoColor=F97316" alt="Rust" />
      <img src="https://img.shields.io/badge/egui%20%2F%20wgpu-0D1117?style=flat-square&logo=windows&logoColor=38BDF8" alt="egui/wgpu" />
      <img src="https://img.shields.io/badge/sysinfo-0D1117?style=flat-square&logo=speedtest&logoColor=22C55E" alt="sysinfo" />
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/zrxsa/zrx-temp-voice-bot"><b>zrx-temp-voice-bot</b></a><br />
      <sub>Discord Temporary Voice Channels Bot featuring a 15-button control panel, HTML transcripts, and a real-time Web Dashboard.</sub><br /><br />
      <img src="https://img.shields.io/badge/JavaScript-0D1117?style=flat-square&logo=javascript&logoColor=FACC15" alt="JavaScript" />
      <img src="https://img.shields.io/badge/Node.js-0D1117?style=flat-square&logo=nodedotjs&logoColor=22C55E" alt="Node.js" />
      <img src="https://img.shields.io/badge/Web%20Dashboard-0D1117?style=flat-square&logo=html5&logoColor=38BDF8" alt="Web Dashboard" />
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/zrxsa/zrx-ticket-bot"><b>zrx-ticket-bot</b></a><br />
      <sub>Dynamic folder-based Discord Ticket System powered by discord.js v14 with HTML transcripts and live slash-command management.</sub><br /><br />
      <img src="https://img.shields.io/badge/JavaScript-0D1117?style=flat-square&logo=javascript&logoColor=FACC15" alt="JavaScript" />
      <img src="https://img.shields.io/badge/discord.js%20v14-0D1117?style=flat-square&logo=discord&logoColor=818CF8" alt="discord.js v14" />
      <img src="https://img.shields.io/badge/Transcripts-0D1117?style=flat-square&logo=files&logoColor=38BDF8" alt="Transcripts" />
    </td>
  </tr>
  <tr>
    <td colspan="2" valign="top">
      <a href="https://github.com/zrxsa/arma-reforger-discord-bot"><b>arma-reforger-discord-bot</b></a><br />
      <sub>Discord controller bot for managing Arma Reforger dedicated servers on Windows Server with isolated process lifecycle control.</sub><br /><br />
      <img src="https://img.shields.io/badge/Python-0D1117?style=flat-square&logo=python&logoColor=38BDF8" alt="Python" />
      <img src="https://img.shields.io/badge/discord.py-0D1117?style=flat-square&logo=discord&logoColor=818CF8" alt="discord.py" />
      <img src="https://img.shields.io/badge/Windows%20Server-0D1117?style=flat-square&logo=windows&logoColor=00A4EF" alt="Windows Server" />
    </td>
  </tr>
</table>

---

### Tech Stack & Tooling

<p align="center">
  <img src="https://img.shields.io/badge/Rust-0D1117?style=for-the-badge&logo=rust&logoColor=F97316" alt="Rust" />
  <img src="https://img.shields.io/badge/JavaScript-0D1117?style=for-the-badge&logo=javascript&logoColor=FACC15" alt="JavaScript" />
  <img src="https://img.shields.io/badge/Python-0D1117?style=for-the-badge&logo=python&logoColor=38BDF8" alt="Python" />
  <img src="https://img.shields.io/badge/PowerShell-0D1117?style=for-the-badge&logo=powershell&logoColor=60A5FA" alt="PowerShell" />
  <img src="https://img.shields.io/badge/SQLite-0D1117?style=for-the-badge&logo=sqlite&logoColor=38BDF8" alt="SQLite" />
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Win32%20%2F%20DWM-0D1117?style=for-the-badge&logo=windows11&logoColor=38BDF8" alt="Win32 / DWM" />
  <img src="https://img.shields.io/badge/Tokio-0D1117?style=for-the-badge&logo=rust&logoColor=E2E8F0" alt="Tokio" />
  <img src="https://img.shields.io/badge/Node.js-0D1117?style=for-the-badge&logo=nodedotjs&logoColor=22C55E" alt="Node.js" />
  <img src="https://img.shields.io/badge/discord.js-0D1117?style=for-the-badge&logo=discord&logoColor=818CF8" alt="discord.js" />
  <img src="https://img.shields.io/badge/Docker-0D1117?style=for-the-badge&logo=docker&logoColor=38BDF8" alt="Docker" />
  <img src="https://img.shields.io/badge/Git-0D1117?style=for-the-badge&logo=git&logoColor=F97316" alt="Git" />
  <img src="https://img.shields.io/badge/GitHub%20Actions-0D1117?style=for-the-badge&logo=githubactions&logoColor=38BDF8" alt="GitHub Actions" />
</p>

---

### GitHub Analytics

<p align="center">
  <img src="https://github-profile-summary-cards.vercel.app/api/cards/profile-details?username=zrxsa&theme=tokyonight" alt="zrxsa Profile Details" width="100%" />
</p>

<p align="center">
  <img src="https://github-readme-stats.vercel.app/api?username=zrxsa&show_icons=true&theme=tokyonight&bg_color=0d1117&border_color=1e293b&title_color=38bdf8&icon_color=f97316&text_color=cbd5e1&include_all_commits=true" alt="zrxsa GitHub Stats" height="175" />
  <img src="https://streak-stats.demolab.com?user=zrxsa&theme=tokyonight&background=0d1117&border=1e293b&ring=f97316&fire=f97316&currStreakLabel=38bdf8&sideLabels=cbd5e1&dates=64748b" alt="zrxsa Contribution Streak" height="175" />
</p>

<p align="center">
  <img src="https://github-readme-stats.vercel.app/api/top-langs/?username=zrxsa&layout=compact&theme=tokyonight&bg_color=0d1117&border_color=1e293b&title_color=38bdf8&text_color=cbd5e1&langs_count=6" alt="Top Languages" height="165" />
</p>

<p align="center">
  <img src="./assets/footer.svg" alt="" width="100%" />
</p>

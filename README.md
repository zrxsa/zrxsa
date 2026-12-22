<p align="center">
  <img src="./assets/banner.svg" alt="zrx — Rust Systems and Windows Desktop Developer" width="100%" />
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

Systems-oriented developer working primarily in **Rust**, **JavaScript (Node.js)**, and **Python** on Windows.

- **Systems & Desktop Engineering:** Diving deep into Win32 windowing, DWM / DirectComposition glass surfaces, shell & tray host internals, GPU-accelerated UI (`GPUI`, `egui`/`wgpu`), and RTL localization.
- **Open-Source Contributor:** Active contributor to [**rustyfiles**](https://github.com/gelenmedya/rustyfiles) — shipping surgical, unit-tested fixes across shell/tray lifecycle, preview pane, DirectLook, drag-and-drop, and input handling.
- **Automation & Security Tooling:** Building low-latency Discord anti-nuke protection bots in Rust (`twilight-rs` + `Tokio`), interactive web-backed Discord systems (`discord.js v14`), and Windows dedicated server controllers.

---

### Open-Source Contributions — [`gelenmedya/rustyfiles`](https://github.com/gelenmedya/rustyfiles)

| Area | Highlights |
|---|---|
| **Win32 Shell & Windowing** | Eliminated tray-host startup races with Explorer (`#4210`), synchronous `WM_SIZE`/`WM_MOVE` `RefCell` borrow faults on window close (`#4765`), and noisy DirectComposition fallback errors on closed windows (`#4766`). |
| **Preview Pane & DirectLook** | Fixed minimized document preview overlays (`#4773`), clipped scrolled-off previews + per-file scroll reset (`#4777`), focus/blur recovery after auto-close (`#4477`), and raising covered/minimized previews with Space (`#4772`). |
| **UX, Drag-and-Drop & Input** | Scoped spring-loaded folders per view slot (`#4781`), suppressed convert ring over folder targets (`#4782`), bound hardware browser Back/Forward keys (`#4783`), and enabled opt-in Arabic, Hebrew, and Persian beta UI (`#4473`). |

<details>
<summary><b>View merged Pull Requests on gelenmedya/rustyfiles</b></summary>
<br />

| PR | Title | Area |
|---|---|---|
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

---

### Featured Projects

<table>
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
    <td width="50%" valign="top">
      <a href="https://github.com/zrxsa/arma-reforger-discord-bot"><b>arma-reforger-discord-bot</b></a><br />
      <sub>Discord controller bot for managing Arma Reforger dedicated servers on Windows Server with isolated process lifecycle control.</sub><br /><br />
      <img src="https://img.shields.io/badge/Python-0D1117?style=flat-square&logo=python&logoColor=38BDF8" alt="Python" />
      <img src="https://img.shields.io/badge/discord.py-0D1117?style=flat-square&logo=discord&logoColor=818CF8" alt="discord.py" />
      <img src="https://img.shields.io/badge/Windows%20Server-0D1117?style=flat-square&logo=windows&logoColor=00A4EF" alt="Windows Server" />
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/gelenmedya/rustyfiles"><b>gelenmedya/rustyfiles</b></a> <sub>(Contributor)</sub><br />
      <sub>Fast Rust file manager &amp; Windows desktop shell replacement — active contributor across Win32, DirectComposition, previews, and RTL.</sub><br /><br />
      <img src="https://img.shields.io/badge/Rust-0D1117?style=flat-square&logo=rust&logoColor=F97316" alt="Rust" />
      <img src="https://img.shields.io/badge/Win32%20%2F%20DWM-0D1117?style=flat-square&logo=windows&logoColor=38BDF8" alt="Win32 / DWM" />
      <img src="https://img.shields.io/badge/GPUI-0D1117?style=flat-square&logo=rust&logoColor=C084FC" alt="GPUI" />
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

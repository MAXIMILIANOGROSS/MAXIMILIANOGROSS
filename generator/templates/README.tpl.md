<!-- GENERATED FILE: edit templates/README.tpl.md, scripts/i18n.py and data/*.json, then run `python3 scripts/build.py`. -->
<div align="center">

<img src="assets/generated/frame-top.svg" alt="" width="100%">

{{LANGBAR}}

<a href="#connect"><img src="{{HERO}}" alt="Maximiliano Olmos Sánchez — Software Developer · Product Builder" width="100%"></a>

<a href="https://github.com/maximiliano-olmos-developer"><img src="https://komarev.com/ghpvc/?username=MAXIMILIANOGROSS&label=%F0%9F%91%81%20PROFILE%20VIEWS&color=00d4ff&style=for-the-badge" alt="Profile views" height="42"></a>

{{NAV}}

**{{t.t1}}**<br>
{{t.t2}}

<sub><i>{{t.sig}}</i></sub>

<br><br>
<img src="{{GD}}ticker.svg" alt="Live status ticker" width="100%">
<img src="assets/generated/pulse.svg" alt="" width="100%">

</div>

{{DIR_OPEN}}

<a id="about"></a>
<img src="assets/sections/{{SD}}about.svg" alt="01 About" width="100%">

<div align="center">

<img src="assets/branding/photo-about.jpg" alt="Maximiliano Olmos Sánchez" width="200">

</div>

<div align="center">

<a href="#recommendations"><img src="{{ACH}}" alt="Highlights" width="100%"></a>

<a href="{{LINKEDIN}}"><img src="https://img.shields.io/badge/{{NRECS}}-LinkedIn%20recommendations-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white&labelColor=0D1117" alt="LinkedIn recommendations"></a>
<a href="https://apps.apple.com/de/developer/maximiliano-olmos-sanchez/id6777932448"><img src="https://img.shields.io/badge/{{NAPPS}}-apps%20on%20the%20App%20Store-0D96F6?style=for-the-badge&logo=apple&logoColor=white&labelColor=0D1117" alt="App Store"></a>
<a href="#podcast"><img src="https://img.shields.io/badge/2-podcasts-FF0033?style=for-the-badge&logo=youtube&logoColor=white&labelColor=0D1117" alt="Podcasts"></a>
<a href="https://github.com/maximiliano-olmos-developer?tab=followers"><img src="https://img.shields.io/github/followers/maximiliano-olmos-developer?label=FOLLOW&style=for-the-badge&logo=github&color=a855f7&labelColor=0D1117" alt="Followers"></a>

</div>

{{t.about1}}

{{t.about2}}

<table>
<tr>
<td width="50%" valign="top">

**{{t.what_h}}**

{{t.what_li}}

</td>
<td width="50%" valign="top">

**{{t.how_h}}**

`{{t.how_flow}}`

{{t.how_p}}

</td>
</tr>
</table>


<img src="assets/generated/pulse.svg" alt="" width="100%">

<a id="products"></a>
<img src="assets/sections/{{SD}}products.svg" alt="02 Product lab" width="100%">

<div align="center">

{{GRID}}

{{WORLDS}}

<details open>
<summary><b>{{t.store_sum}}</b></summary>

<br>

<img src="assets/screenshots/appstore.png" alt="App Store developer page: Island Crew, TOMAGUA, CARBONUXIS, Lebenslaufy, ENODEUS" width="720">

</details>

<details open>
<summary><b>{{t.eco_sum}}</b></summary>

<br>

<div align="center">

<img src="assets/screenshots/ecosystem.jpg" alt="Island Crew ecosystem" width="100%">

<sub>{{t.eco_cap}}</sub>

</div>

</details>

<sub>{{t.status_note}}</sub>

</div>

<a id="radar"></a>
<img src="assets/sections/{{SD}}radar.svg" alt="03 Project radar" width="100%">

<div align="center">

<img src="{{RADAR}}" alt="Project radar" width="100%">

<picture><source media="(max-width: 700px)" srcset="{{GRAV_N}}"><img src="{{GRAV}}" alt="Software gravity: public repositories as orbiting bodies" width="100%"></picture>

</div>

<img src="assets/generated/pulse.svg" alt="" width="100%">

<a id="building"></a>
<img src="assets/sections/{{SD}}building.svg" alt="04 Currently building" width="100%">

<div align="center">

<img src="{{GD}}terminal.svg" alt="System status terminal (visual only)" width="100%">

</div>

{{t.call_p}}

<details>
<summary><b>{{t.gal_sum}}</b></summary>

<br>

<div align="center">

<img src="assets/screenshots/centralita-ui.jpg" alt="Island Crew AI Office: switchboard interface" width="100%">
<img src="assets/screenshots/centralita-ui-alt.jpg" alt="Island Crew AI Office: alternative layout" width="100%">

<table>
<tr>
<td width="50%"><img src="assets/screenshots/call-center-hardware.jpg" alt="Island Crew AI Call Center hardware concept" width="100%"></td>
<td width="50%"><img src="assets/screenshots/centralita-promo-en.jpg" alt="Island Crew Centralita promo (English)" width="100%"></td>
</tr>
<tr>
<td colspan="2"><img src="assets/screenshots/centralita-promo-es.jpg" alt="Island Crew Centralita promo (Spanish)" width="100%"></td>
</tr>
</table>

<sub>{{t.gal_note}}</sub>

</div>

</details>

<details>
<summary><b>{{t.road_sum}}</b></summary>

<br>

{{t.road_tbl}}

</details>

<a id="pipeline"></a>
<img src="assets/sections/{{SD}}pipeline.svg" alt="05 Engineering pipeline" width="100%">

<div align="center">

<img src="{{GD}}pipeline.svg" alt="Animated engineering pipeline: idea to iterate" width="100%">

<picture><source media="(max-width: 700px)" srcset="{{DEVLOG_N}}"><img src="{{DEVLOG}}" alt="Development log" width="100%"></picture>

</div>

<details>
<summary><b>{{t.pipe_sum}}</b></summary>

```mermaid
flowchart LR
    A(["✦ IDEA"]) ==> B["⌕ RESEARCH"] ==> C["◐ DESIGN"] ==> D["▦ ARCHITECTURE"] ==> E["⌘ DEVELOP"] ==> F["✓ TEST / QA"] ==> G["⇪ DEPLOY"] ==> H(["↻ ITERATE"])
    H -. "🔁 feedback · users · data" .-> A
    classDef c1 fill:#062a3a,stroke:#00d4ff,stroke-width:3px,color:#e6fbff
    classDef c2 fill:#2a0f45,stroke:#a855f7,stroke-width:3px,color:#f3e8ff
    classDef c3 fill:#3a0d26,stroke:#f472b6,stroke-width:3px,color:#ffe4f1
    classDef c4 fill:#3a2a05,stroke:#fbbf24,stroke-width:3px,color:#fff7db
    classDef c5 fill:#06301f,stroke:#34d399,stroke-width:3px,color:#e3fff3
    class A,B c1
    class C,D c2
    class E,F c3
    class G c4
    class H c5
    linkStyle 0,1 stroke:#00d4ff,stroke-width:3px
    linkStyle 2,3 stroke:#a855f7,stroke-width:3px
    linkStyle 4,5 stroke:#f472b6,stroke-width:3px
    linkStyle 6 stroke:#fbbf24,stroke-width:3px
    linkStyle 7 stroke:#34d399,stroke-width:2px
```

</details>

<details>
<summary><b>{{t.prin_sum}}</b></summary>

<br>

{{t.prin}}

</details>

<a id="stack"></a>
<img src="assets/sections/{{SD}}stack.svg" alt="06 Tech stack" width="100%">

<div align="center">

<img src="{{ORBIT}}" alt="Technology orbit" width="100%">

</div>

<details>
<summary><b>{{t.icons_sum}}</b></summary>

<br>

<div align="center">

<img src="https://skillicons.dev/icons?i=swift,kotlin,python,ts,js,html&theme=dark" alt="Languages"><br>
<img src="https://skillicons.dev/icons?i=fastapi,nextjs,firebase,supabase,sqlite,vercel&theme=dark" alt="Frameworks and services"><br>
<img src="https://skillicons.dev/icons?i=git,github,xcode,androidstudio,vscode&theme=dark" alt="Tools">

</div>

</details>

<div align="center">

<sub>{{t.stack_note}}</sub>

</div>

<a id="career"></a>
<img src="assets/generated/pulse.svg" alt="" width="100%">

<details open>
<summary><b>{{t.pld_sum}}</b></summary>

<br>

<div align="center">

<img src="{{CAREER}}" alt="Career journey from NDT inspector to software builder" width="100%">

<br>

<img src="{{CSTATS}}" alt="Career numbers: 19+ years in NDT, 300+ aircraft inspections, Miura 1, iOS app live" width="100%">

</div>

{{t.pld_p}}

{{t.pld_li}}

<div align="center">

<picture><source media="(max-width: 700px)" srcset="{{STANDARDS_N}}"><img src="{{STANDARDS}}" alt="{{t.std_h}}" width="100%"></picture>

<br><br>

<picture><source media="(max-width: 700px)" srcset="{{MAPPING_N}}"><img src="{{MAPPING}}" alt="What NDT methods taught me about code" width="100%"></picture>

</div>

<sub>{{t.pld_legend}}</sub>

<div align="center">

<table>
<tr>
<td width="33%"><img src="assets/screenshots/sr-1.jpg" alt="Fluorescent penetrant inspection of an engine component at SR Technics" width="100%"></td>
<td width="33%"><img src="assets/screenshots/sr-2.jpg" alt="At SR Technics Zürich with a jet engine" width="100%"></td>
<td width="33%"><img src="assets/screenshots/sr-3.jpg" alt="SR Technics FPI inspection line" width="100%"></td>
</tr>
</table>

<sub>{{t.sr_cap}}</sub>

<table>
<tr>
<td width="25%"><img src="assets/screenshots/pld-1.jpg" alt="Inspecting a rocket tank section at PLD Space" width="100%"></td>
<td width="25%"><img src="assets/screenshots/pld-2.jpg" alt="At the PLD Space workshop" width="100%"></td>
<td width="25%"><img src="assets/screenshots/pld-3.jpg" alt="Rocket launch" width="100%"></td>
<td width="25%"><img src="assets/screenshots/pld-4.jpg" alt="Rocket lifting off the launch rail" width="100%"></td>
</tr>
</table>

<sub>{{t.pld_cap}}</sub>

</div>

</details>

<a id="recommendations"></a>
<img src="assets/generated/pulse.svg" alt="" width="100%">

<details open>
<summary><b>{{t.recs_sum}}</b></summary>

<br>

<div align="center">

<a href="{{LINKEDIN}}"><img src="assets/generated/recommendations.svg" alt="LinkedIn recommendations carousel" width="100%"></a>

</div>

{{t.recs_p}}

<details>
<summary><b>{{t.recs_all}}</b></summary>

<br>

{{RECS_ALL}}

</details>

</details>

<a id="podcast"></a>
<img src="assets/generated/pulse.svg" alt="" width="100%">

<details open>
<summary><b>{{t.pod_sum}}</b></summary>

<br>

<div align="center">

{{PODCAST}}

</div>

</details>

<a id="art"></a>
<img src="assets/generated/pulse.svg" alt="" width="100%">

<details open>
<summary><b>{{t.art_sum}}</b></summary>

<br>

<div align="center">

{{ARTE}}

</div>

</details>

<a id="metrics"></a>
<img src="assets/sections/{{SD}}metrics.svg" alt="07 Verified metrics" width="100%">

<div align="center">

<img src="{{GD}}stats.svg" alt="Verified GitHub metrics generated from the GitHub API" width="100%">

<picture><source media="(max-width: 700px)" srcset="{{TELE_N}}"><img src="{{TELE}}" alt="Development telemetry" width="100%"></picture>

{{SNAKE}}

</div>

<details>
<summary><b>{{t.repos_sum}}</b></summary>

<br>

{{REPOS}}

<sub>{{t.refreshed}} {{UPDATED}}</sub>

</details>

<a id="studio"></a>
<img src="assets/sections/{{SD}}studio.svg" alt="08 Repo Studio" width="100%">

<div align="center">

<sub>{{t.studio_note}}</sub>

{{STUDIO}}

</div>

<img src="assets/generated/pulse.svg" alt="" width="100%">

<a id="lab"></a>
<img src="assets/sections/{{SD}}lab.svg" alt="08 Open source and labs" width="100%">

{{t.lab_hdr}}
{{LAB}}

<details>
<summary><b>{{t.beyond_sum}}</b></summary>

<br>

<div align="center">

<img src="assets/screenshots/cabra-beats.jpg" alt="Cabra Beats DJ goat in the studio" width="48%"> <img src="assets/screenshots/dj-goat.png" alt="DJ goat" width="22%"> <img src="assets/screenshots/mascot.png" alt="Island Crew call-center goat" width="22%">

</div>

{{t.beyond_p}}

<a href="https://www.youtube.com/@IslandCrewYT"><img src="https://img.shields.io/badge/CABRA_BEATS_·_YOUTUBE-@IslandCrewYT-FF0000?style=for-the-badge&logo=youtube&logoColor=white"></a> <sub>{{t.yt_note}}</sub>

</details>

<details>
<summary><code>sudo reveal_more</code></summary>

<br>

```text
[sudo] password for maximiliano: ********
Access granted.

> This profile is generated by its own scripts (scripts/build.py).
> Every number above is pulled from the GitHub API — or it isn't shown.
> Fun fact: the radar sweeps once every 12 seconds. Nobody asked, it just felt right.
> The next build is already running. Check back soon.
```

</details>

<a id="connect"></a>
<img src="assets/sections/{{SD}}connect.svg" alt="09 Connect" width="100%">

<div align="center">

### {{t.c_q}}

{{t.c_p}}

<a href="https://wa.me/34613191271"><img src="https://img.shields.io/badge/WhatsApp-%2B34%20613%2019%2012%2071-25D366?style=for-the-badge&logo=whatsapp&logoColor=white" alt="WhatsApp +34 613 19 12 71" height="40"></a>&nbsp;&nbsp;<a href="mailto:maximilianolmos89@gmail.com"><img src="https://img.shields.io/badge/Email-maximilianolmos89%40gmail.com-EA4335?style=for-the-badge&logo=gmail&logoColor=white" alt="maximilianolmos89@gmail.com" height="40"></a>

<a href="{{LINKEDIN}}"><img src="https://img.shields.io/badge/LINKEDIN-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white"></a>
<a href="https://github.com/{{OWNER}}"><img src="https://img.shields.io/badge/GITHUB-181717?style=for-the-badge&logo=github&logoColor=white"></a>
<a href="{{SITE}}"><img src="https://img.shields.io/badge/ENODEUS-00D4FF?style=for-the-badge&logo=googlechrome&logoColor=black"></a>
<a href="https://islandcrew.es"><img src="https://img.shields.io/badge/ISLANDCREW.ES-0D1117?style=for-the-badge&logo=googlechrome&logoColor=00D4FF"></a>
<a href="https://www.youtube.com/@IslandCrewYT"><img src="https://img.shields.io/badge/YOUTUBE-@IslandCrewYT-FF0000?style=for-the-badge&logo=youtube&logoColor=white"></a>
<a href="https://lebenslaufy.com"><img src="https://img.shields.io/badge/LEBENSLAUFY.COM-D32F2F?style=for-the-badge&logo=googlechrome&logoColor=white"></a>

<img src="{{BD}}footer.svg" alt="Think. Build. Ship. Evolve." width="100%">

<a href="https://wa.me/34613191271"><img src="https://img.shields.io/badge/WhatsApp-%2B34%20613%2019%2012%2071-25D366?style=for-the-badge&logo=whatsapp&logoColor=white" alt="WhatsApp"></a>&nbsp;<a href="mailto:maximilianolmos89@gmail.com"><img src="https://img.shields.io/badge/Email-maximilianolmos89%40gmail.com-EA4335?style=for-the-badge&logo=gmail&logoColor=white" alt="Email"></a>

<img src="assets/generated/frame-bottom.svg" alt="" width="100%">

</div>

{{DIR_CLOSE}}

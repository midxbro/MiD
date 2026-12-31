<p align="center">
  <img src="media/mid.png" width="108" alt="MiD logo">
</p>

<h1 align="center">MiD</h1>

<p align="center">
  <strong>MiD Client</strong> — A clean, lightweight Minecraft launcher built for performance, simplicity, and seamless gameplay.
</p>

<p align="center">
  <strong>Windows x64</strong> &nbsp; · &nbsp; <strong>v0.1.0</strong> &nbsp; · &nbsp; In testing
</p>

<p align="center">
  <a href="#quick-start">Quick start</a> &nbsp; · &nbsp;
  <a href="#inside-mid">Features</a> &nbsp; · &nbsp;
  <a href="#make-the-hud-yours">HUD controls</a> &nbsp; · &nbsp;
  <a href="#faq">FAQ</a>
</p>

<p align="center">
  <img src="media/launcher.png" width="840" alt="MiD home screen with the Midnight skin, instance selector and Play button">
</p>

Keep a survival world with its own mods and a separate PvP setup with just the essentials. Pick either one from the arrow beside **Play**. In game, press <kbd>Right Shift</kbd> to choose what stays on screen.

> **Not an official Minecraft product. Not approved by or associated with Mojang or Microsoft.**

## Quick start

MiD 0.1.0 is in testing. Public downloads are planned for the **Releases** section of this repository. The steps below are for players who already have a test build.

1. **Choose one Windows package.** Run `MiDClient-Setup.exe` or extract the entire `MiDClient-Portable.zip` and open `MiDClient.exe`.
2. **Set up your account.** Open **Account** and sign in with a Microsoft account that owns Minecraft Java Edition. Minecraft is sold separately.
3. **Install the HUD build.** Go to **Versions → Java → Fabric → Recommended**. Choose **26.4.1** with the green **With Client HUD** label.
4. **Start playing.** Select your instance on the home screen, click **Play**, and enter a world.

The recommended setup uses **Java 25** and **Fabric Loader 0.20.1 or newer**. MiD installs Fabric API, Sodium, Lithium, FerriteCore, Entity Culling, CustomSkinLoader and the MiD HUD with this profile.

## Inside MiD

| In-game HUD | Downloaded mods |
| :--- | :--- |
| [![Transparent module browser over the game world](media/hud.png)](media/hud.png) | [![Installed mods with version numbers and individual switches](media/downloads.png)](media/downloads.png) |
| Search modules and adjust your layout while you play. | See which mods are active for the selected instance. |

- **Mod library** — Browse Modrinth, switch local JARs on or off, and save a copy of a mod before updating it. For Horizon, choose **Mods** beside an installed build.
- **Skin preview** — Drag to rotate your character, check the outer layers and double-click to reset the view. Import a PNG or keep Midnight.
- **World Vault** — Back up your worlds before trying a mod. Restore a world as a separate copy so the original stays intact.
- **Captures** — Press <kbd>F2</kbd> to take a screenshot. Open **Captures** to browse thumbnails and view a shot without leaving the game.

## Make the HUD yours

For a small PvP layout, search for **FPS**, **Ping** and **CPS**, then switch them on. Press <kbd>H</kbd> in the world to open the editor. Drag each widget into place and scroll over it to resize it.

| Default control | Action |
| --- | --- |
| <kbd>Right Shift</kbd> | Open the module browser |
| <kbd>Ctrl</kbd> + <kbd>F</kbd> | Search across categories |
| <kbd>Enter</kbd> | Open the first search result |
| Middle-click a module | Assign a shortcut |
| Right-click a widget in the editor | Change its style |
| Hold <kbd>C</kbd> and scroll | Adjust zoom with Zoom and Scroll Zoom enabled |

**Tip** — Reset in the HUD Editor restores widget positions and sizes. It keeps your colors and enabled modules.

## FAQ

**Does every version include the HUD?**

The integrated HUD in MiD 0.1.0 targets Fabric 26.4.1. The launcher also supports Vanilla, Forge, NeoForge, Quilt and Horizon profiles.

**Can I install a mod while Minecraft is running?**

You can add files from the launcher. **ML / Mods Reload** refreshes MiD settings and calls compatible mod reload hooks. Restart Minecraft to load new or changed Java JARs.

**Where are my backups and logs?**

Open **Settings → Tools** and select an instance. Use **World Vault** for backups, **Diagnostics** for logs and **Notes** for reminders. Close Minecraft before restoring worlds.

**How do I report a bug?**

Include your MiD version, Windows version, game version, loader and the steps that reproduce the problem. Remove account details, tokens, API keys and private paths from screenshots or logs before sharing them.

---

<p align="center"><strong>MiD Client</strong> &nbsp; · &nbsp; KodaCodeStudio</p>

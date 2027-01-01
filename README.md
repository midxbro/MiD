<p align="center">
  <img src="./mid.png" width="104" alt="MiD Client logo">
</p>
<h1 align="center">MiD Client</h1>
<p align="center">A lightweight Minecraft launcher for Windows with a customizable in-game HUD.</p>
<p align="center"><b>0.1.0 Beta</b> &nbsp; · &nbsp; Windows x64 &nbsp; · &nbsp; Fabric 26.4.1 HUD</p>
<p align="center">
  <a href="https://midxbro.github.io/MiD/"><b>Download page</b></a> &nbsp; · &nbsp;
  <a href="https://github.com/midxbro/MiD/releases">Releases</a> &nbsp; · &nbsp;
  <a href="https://github.com/midxbro/MiD/issues/new/choose">Report a bug</a>
</p>

![MiD Client launcher home screen](./launcher.png)

## Download for Windows

| Package | Size | How to start |
| --- | ---: | --- |
| [**Windows Installer**](https://www.dropbox.com/scl/fi/0m6ty84kwjodk1fho0adn/MiDClient-Setup.exe?rlkey=zy6nicnmvd4tiybnk1rhdkltt&st=iz26cy4j&dl=1) | 105.4 MiB | Recommended. Verify the EXE, then follow the setup prompts. |
| [**Windows Portable ZIP**](https://www.dropbox.com/scl/fi/uiu1fjw9t4url92xpjnte/MiDClient-Windows-x64.zip?rlkey=x4y6l5eznf1getwg4f2z2ny4i&st=glm6jgvl&dl=1) | 114.1 MiB | Extract both archives as described below. |

Both downloads are for **64-bit Windows only**. Linux, macOS and Android are coming soon. By downloading, you agree to the [MiD Client licence](./LICENSE.txt).

> **Portable setup**  
> Extract `MiDClient-Windows-x64.zip`, then extract the inner `MiDClient-Portable.zip` into its own folder. Run `MiDClient.exe` there. Keep its DLLs and engine folder together. Skip the separate `build` folder.

### Verify before opening

Choose **Verify file** on the download page and select the EXE or the original outer ZIP. The browser checks the file locally. You can also run the matching PowerShell command from your download folder and compare the result with [SHA256SUMS.txt](./site/SHA256SUMS.txt).

```powershell
Get-FileHash .\MiDClient-Setup.exe -Algorithm SHA256
Get-FileHash .\MiDClient-Windows-x64.zip -Algorithm SHA256
```

If the hash differs, stop and download a fresh copy. A match confirms the file agrees with the published checksum. It cannot establish publisher identity or guarantee software safety.

## Set up your first profile

1. Open **Accounts & Skins** and choose your profile. Online servers can require an authenticated Microsoft account with multiplayer permissions.
2. Open **Versions → Java → Fabric** and select **26.4.1** for the integrated MiD HUD.
3. Choose a theme in **Settings**. Manage installed mods in **Library** and restart Minecraft after changing Java mods.
4. Enter a world and press **Right Shift** to open the HUD.

| Key | In game |
| --- | --- |
| **Right Shift** | Search modules, change settings and choose a theme |
| **H** | Arrange HUD widgets |
| **F2** | Take a screenshot |
| **Esc** | Open the pause menu |

## Inside MiD

| Launcher themes | In-game HUD |
| :---: | :---: |
| ![Launcher theme gallery](./themes.png) | ![HUD theme browser](./hud.png) |

<details>
<summary><b>View the installed mods library</b></summary>

![Installed mods and enable controls](./downloads.png)

</details>

## Updates and support

Follow [GitHub Releases](https://github.com/midxbro/MiD/releases) or subscribe to the [release feed](https://github.com/midxbro/MiD/releases.atom). For bugs, include your MiD version, Windows version and steps to reproduce. Remove account details and tokens from screenshots and logs.

[Security reporting](./SECURITY.md) · [Website deployment](./DEPLOY.md) · [Software licence](./LICENSE.txt)

This repository contains the download website and public documentation. The launcher and HUD source remain private.

MiD Client is an independent project. It is not an official Minecraft product and is not approved by or associated with Mojang or Microsoft.

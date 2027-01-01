# github-resources

Logos, icons and artwork for rayne.studio projects.

| Folder | What's inside |
|---|---|
| `general/` | GitHub marks for READMEs |
| `branding/rayne.studio/` | Studio logos, the nawa wordmark and its screenshot |
| `branding/rise/` | Rise header images, banners and icons used in READMEs and release notes |
| `branding/rise/icons/app/` | Rise Player app icons: `release`, `preview` and `experimental` |
| `branding/rise/icons/core/` | Rise Player core icons, for the Rust core repo: `logo` and `icon`, each with `release` and `preview` |
| `branding/rise/icons/files/` | File type icons: audio, video, playlist, subtitles, extension |
| `branding/rise/icons/extensions/` | Icons for Rise Player extensions |
| `branding/rise/icons/services/` | Apple Music, Spotify, YouTube Music and Deezer icons |
| `branding/rise/dmg/` | macOS installer backgrounds: `release`, `preview` and `experimental` |

**Don't move or rename the files directly inside `branding/rise/` and `general/`.** READMEs and release notes link to them.

## App icons

Each channel has `macos`, `windows` and `linux` artwork as SVG and PNG, and for macOS:

- an Icon Composer file (`AppIcon.icon`, `AppIconPreview.icon` or `AppIconExperimental.icon`) with default, dark, clear and tinted looks. Add it to the Xcode project and set its name as the app icon.
- a matching `.icns`, made by Xcode, for anything that can't use `.icon`. It only goes up to 256×256, so use `macos.png` for anything bigger.

![Every look of the macOS icons](branding/rise/icons/app/preview.png)

## Core icons

For the repo that holds the Rust core of Rise Player. There are two styles:

- `logo/`: the striped tile with a glass cog
- `icon/`: the cog shape on its own, with a play button

Each has `release` and `preview`, with `macos`, `windows` and `linux` artwork as SVG and PNG.

![Every core icon](branding/rise/icons/core/preview.png)

## DMG backgrounds

Each channel has `light`, `light-wordmark`, `dark` and `dark-wordmark`. A disk image can only hold one background, so pick one.

The wordmark ones are labelled PREVIEW in `preview` and EXPERIMENTAL in `experimental`.

| | 600×400 window | 1200×800 window |
|---|---|---|
| Background | `background-600x400-window.png` | `background.tiff` |
| Window height with title bar | 432 | 832 |
| Rise Player position | 165, 200 | 330, 400 |
| Applications position | 435, 200 | 870, 400 |
| Icon size | 96 | 192 |
| Text size | 12 | 16 |

![DMG backgrounds](branding/rise/dmg/preview.png)

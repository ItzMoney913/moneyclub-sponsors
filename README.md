# The Money Club - Host Night sponsor site

This folder is the little website the world reads to know which groups can host a branded night.
Put it on GitHub Pages (free). Nothing here needs a world re-upload: change the files, and the next
person who joins the world gets the new list.

## The files

| File | What it is |
|---|---|
| `sponsors.json` | The list of sponsor groups (the order = the slot number, starting at 0) |
| `logo_0.png` ... `logo_11.png` | Each group's logo. Transparent PNG, about 1024 x 1024, logo centred |
| `flyer_0.png` ... `flyer_11.png` | Each group's flyer for the ad screens. 1080 x 1920 (portrait 9:16) |

The world has 12 slots (0 to 11). Slot 0 is the first group in `sponsors.json`, slot 1 the second, and so on.
`logo_0.png` / `flyer_0.png` belong to slot 0. The demo group "Velvet Society" is in slot 0 right now so you
can test it - replace it with your first real sponsor.

## sponsors.json

```json
{
  "groups": [
    { "name": "Velvet Society", "color": "#2EE6C8", "hosts": ["HostNameA", "HostNameB"] },
    { "name": "Next Group",     "color": "#FF3B7F", "hosts": ["TheirHost"] }
  ]
}
```

- `name` - shown on the facade marquee, the gate sign and the host panel ("THE MONEY CLUB PRESENTS ...").
- `color` - the group's colour (hex). The light lines, LED floor, screens and banner glow fade to it.
- `hosts` - VRChat display names (exactly as written in VRChat) of the people allowed to start that group's night.

## Automatic roles (no promoting needed)

At the top of `sponsors.json`:

```json
"admins":     ["NameA", "NameB"],
"staff":      ["SecurityName"],
"bartenders": ["BartenderName"],
```

Anyone whose VRChat display name (exactly as shown in VRChat) is in one of these lists gets that role
automatically as soon as they join ANY instance of the world - no one has to promote them.
- `admins`: full admin (staff panels, VIP rooms, door, stage control, promoting others).
- `staff`: security staff (door / check-in, staff booth).
- `bartenders`: can use the bar.
Remove a name to take the role away (it applies to people who join after the change).

`managers` (top of the file) - VRChat display names of people YOU trust to turn on ANY group's night
(the NEXT GROUP button). ItzMoneyy913 can always do it. Nobody else can - not instance owners, not promoted
admins - so someone who makes their own instance of the world can't put up a sponsor's branding.
Example: `"managers": ["TrustedStaff1", "TrustedStaff2"]`

## Adding a group after they pay on Patreon

1. Add them to `sponsors.json` (next free slot = next position in the list).
2. Upload their logo as `logo_<slot>.png` and their flyer as `flyer_<slot>.png`.
3. Commit / upload. Done - give it a minute for GitHub Pages to update.

To remove a group, delete them from the list (and leave or replace the images). If you remove a group from the
middle, everyone after it moves up one slot, so move their images too - or just replace that group with a new one.

## In the world

- A listed host walks up to the **HOST NIGHT** panel in the lobby (next to the Money Card) and taps **HOST MY GROUP**.
- Everyone in that instance sees the takeover: group logo on all 12 glass banners, their flyer mixed into all
  the ad screens, their colour through the lights, and "THE MONEY CLUB PRESENTS <name>" on the marquee and gate sign.
- **END HOST NIGHT** (the host or an admin) puts the club back to normal.
- You (and anyone in `managers`) see **MANAGER: NEXT GROUP** to turn on any group's night yourselves.
- A group's own listed hosts can start THEIR group's night in any instance (that's what they paid for).
- **END HOST NIGHT** works for the host, managers, and the instance's admins (ending only removes branding).

## Setting up GitHub Pages (one time)

1. Sign in to github.com and create a new **public** repository named `moneyclub-sponsors`.
2. Upload everything in this folder (Add file -> Upload files).
3. Settings -> Pages -> Source: "Deploy from a branch", Branch: `main`, folder `/ (root)` -> Save.
4. After a minute your site is at `https://itzmoney913.github.io/moneyclub-sponsors/`.
   Open `https://itzmoney913.github.io/moneyclub-sponsors/sponsors.json` in a browser to check -
   you should see the list, not a 404 page.
5. The world reads from exactly that address, so the repository must be named `moneyclub-sponsors`
   and the files must sit in its top folder (not inside another folder).

GitHub Pages is on VRChat's trusted list, so images and the list load for everyone without them having to
turn on "Allow Untrusted URLs".

# EFF Diceware Passphrase Entry + Uppercase Mnemonic Display

This is a fork of [SeedSigner](https://github.com/SeedSigner/seedsigner) (based on v0.8.6) that
adds two GUI-only features. **No changes were made to `embit`, BIP-39/BIP-32 derivation, or
PSBT/signing logic** — everything below is confined to entry/display screens, a new bundled
wordlist resource, and settings.

## What's new

### 1. EFF Diceware-assisted passphrase entry

SeedSigner's stock BIP-39 passphrase entry is a character-by-character on-screen keyboard, which
is slow and error-prone for a long passphrase. This fork adds a second entry mode, built from
[EFF's large Diceware wordlist](https://www.eff.org/deeplinks/2016/07/new-wordlists-random-passphrases)
(7,776 words), that works exactly like SeedSigner's existing BIP-39 seed-word entry: type the
first few letters of a word and pick it from a filtered candidate list, one word at a time.

This is aimed at people who generate their passphrase as a physical dice-roll Diceware phrase
(e.g. 8 words) and want a fast, low-error way to re-enter it on-device, instead of hunting for
each character on a virtual keyboard.

- When adding a passphrase, you now get a choice: **Free-form entry** (the original keyboard) or
  **EFF wordlist** (the new autocomplete flow).
- The number of words is configurable in Settings (see below); default is **8**.
- Passphrase words are stored uppercase (BIP-39 passphrases are case-sensitive), matching
  common practice for engraving on uppercase-only metal backup plates.
- Editing an existing passphrase from the review screen correctly returns you to whichever entry
  mode you originally used.

### 2. Uppercase BIP-39 mnemonic entry

The standard 12/24-word seed phrase entry screen now displays letters and candidate words in
**uppercase**, to match uppercase-only metal seed backup plates. This is purely a rendering
change — the underlying words matched against the BIP-39 wordlist, and the mnemonic/checksum
itself, are completely unaffected (still lowercase internally, exactly as required by `embit`).

## How to use it on the device

1. Load or generate a seed as usual.
2. From the seed's finalize screen, choose **Passphrase**.
3. Pick **Free-form entry** (original behavior) or **EFF wordlist** (new).
4. For EFF wordlist mode: for each word, type a few letters and select the match from the list,
   same as seed word entry. Repeat for all configured words.
5. You'll land on the existing passphrase review screen, which shows the resulting fingerprint
   change and the full passphrase — unchanged from stock SeedSigner.

To change the passphrase word count: **Settings → Advanced → EFF passphrase word count** (6–12
words).

## Building and running this fork

The application code here (`src/`) is a drop-in replacement for stock SeedSigner — the standard
[Developer Local Build Instructions](../README.md#developer-local-build-instructions) and
[Raspberry Pi OS build instructions](raspberry_pi_os_build_instructions.md) apply unchanged.

### Building a full SeedSigner OS image (recommended)

Official-style images are built with the separate
[seedsigner-os](https://github.com/SeedSigner/seedsigner-os) repo. To build an image from this
fork instead of upstream SeedSigner:

```bash
git clone --recursive https://github.com/SeedSigner/seedsigner-os.git
cd seedsigner-os

# Production image (no SSH, no dev tooling — same security model as an official release)
SS_ARGS="--pi0 --app-repo=https://github.com/mr21free/seedsigner-eff-passphrase.git --app-branch=eff-passphrase-and-uppercase-entry" \
  docker compose up --force-recreate --build

# Developer image (adds SSH + a persistent /mnt/data partition for fast iteration —
# NOT air-gapped, do not use with real/production seeds)
SS_ARGS="--dev --pi0 --app-repo=https://github.com/mr21free/seedsigner-eff-passphrase.git --app-branch=eff-passphrase-and-uppercase-entry" \
  docker compose up --force-recreate --build
```

Swap `--pi0` for `--pi2`/`--pi4`/`--pi02w`/`--all` to match your board. The resulting `.img` file
appears under `seedsigner-os/images/`. See `seedsigner-os/docs/building.md` for full details.

Flash the image to a microSD card with [Raspberry Pi Imager](https://www.raspberrypi.com/software/)
("Use custom image"), then boot your device from it.

### Important safety notes

- This fork has **not** gone through SeedSigner's official release/signing/verification process.
  Treat it with the same scrutiny you'd give any unverified build: review the diff yourself
  before trusting it with real funds.
- The **developer image** enables SSH and USB networking for convenience during testing — this
  breaks the air-gapped security model SeedSigner is designed around. Only ever use the dev image
  with a throwaway/test seed, never a real one.
- The **production image** (no `--dev`) has no SSH server and no persistent storage, matching
  official SeedSigner's stateless, air-gapped design — this is the one to use for real signing,
  once you've reviewed the code and are satisfied with it.

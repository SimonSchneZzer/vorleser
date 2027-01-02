# Changelog

Neueste Version oben. Der Abschnitt einer Version wird beim Veröffentlichen als Release-Notiz übernommen und
erscheint in der App unter „What's new“. **Einträge auf Englisch.** **Die erste Zeile erscheint in der
Update-Karte der App** – kurz und für Nutzer formulieren.

## 3.3.6
Even more privacy: problem reports now come straight to us, with no other company in between.

- **Report a problem:** until now, an outside service passed your report on to us. That is no longer needed. As before,
  you see what is sent along, and you can leave the technical details out.

## 3.3.5
Reading selected text works in more apps – and macOS now keeps the permission after updates.

- **Selected text:** Vorleser now also finds the selection in apps like the ChatGPT app, and with shortcuts that use ⇧.
  Before, it sometimes said "No selected text found" and offered the clipboard instead.
- **Shortcut always works:** the shortcut now reaches Vorleser in every app, also on newer macOS versions where it
  sometimes did nothing at all.
- **Copy, then shortcut:** copied something in the last 30 seconds and nothing is selected? The shortcut reads it
  right away – this also works without any permission.
- **Clearer help:** if macOS blocks an app, the small player says which one and opens the right settings. In
  Settings › App there is now a button to open the permission settings and "Default" to restore Control + Option + V.
- **Small player:** it is no longer see-through and its shadow is no longer cut off.
- **Permission stays:** after this update, allow Vorleser under Accessibility one last time – from now on macOS keeps
  the permission across updates instead of asking again each time.

## 3.3.2
Your own voice now installs on Windows again.

- **Own voice on Windows:** setting up your own voice stopped with "The voice model could not be loaded" on every
  attempt. It now installs and reads as expected – files that were already downloaded are reused.

## 3.3.1
Safer updates: Vorleser now only installs updates that are signed by us.

- **Signed updates:** every update is signed, and Vorleser checks the signature before downloading anything. An update
  that was tampered with, or comes from anywhere else, is never installed.
- **Stricter checks for small updates:** a partial update can only change files inside the app itself.

## 3.3.0
A calmer look: your text now sits in its own card.

- **New frame:** the sidebar, the bar at the top and the player now form one surface without dividing lines – only
  your text (and the settings) sit in a rounded card inside it.
- **New download page address:** simon.schnetzer.at/vorleser – the old address forwards there.

## 3.2.1
Dialogs now close when you click next to them.

- **Dialogs:** clicking the dimmed background closes any dialog, just like Cancel or Esc. Selecting text inside a
  dialog and releasing the mouse outside does not close it.

## 3.2.0
Updates now download by themselves – Vorleser tells you when one is ready.

- **Automatic updates:** new versions download quietly in the background. A card only appears once everything is
  ready – restart right away or later (the update is then installed when you quit). You can turn this off under
  Settings › App.
- **New animations:** the update card shows when an update has landed, and after restarting the new version number
  rolls into place.
- **Tour:** the first-start tour now also shows how to sort your library.

## 3.1.0
Sort your library your way: drag texts into the order you like.

- **Your own order:** the new icon next to "Library" switches between "Recently played" (as before) and your own
  order. Your order is kept when you switch back and forth, and listening no longer moves anything to the top.
- **Drag and drop:** hold a text and drag it up or down – the others make room and it clicks softly into place.
  Without dragging, use "…" › Move up / Move down. New texts appear at the top.
- **Short tour:** after the update, a three-step tour shows how it works (only once).
- **Smoother library:** when the order changes, entries now glide to their new place instead of jumping.

## 3.0.8
German voices Conrad, Katja, Seraphina and others are back in the voice list.

- **Voices:** Microsoft removed several German online voices from its voice list (Conrad, Katja, Seraphina,
  Florian, Amala, Killian), although they still work. Vorleser now keeps every voice it has known, so they no
  longer disappear – also after a reinstall. The new German voices Tanja and Christoph appear as well.

## 3.0.7
Prepared texts now export in seconds – and the export dialog shows it.

- **Export dialog:** if a text is fully prepared, the dialog says so and every format shows its real size and
  "in seconds". If only part is prepared, it shows how many sections are still generated during export.
- **Faster export:** prepared texts are put together on all processor cores instead of one after the other – an
  audiobook of about 50 minutes is ready as M4B in about 5 seconds on a Mac (before: about 17).
- **Clearer progress:** while exporting a prepared text the dialog says "Putting it together" instead of "Generating audio".

## 3.0.6
Closing and quitting no longer freeze the app, and "Read anywhere" works reliably on Windows.

- **Mac:** closing the window (⌘W) or quitting from the menu or Dock no longer freezes Vorleser.
- **Windows:** opening Vorleser a second time now brings the open window to the front instead of starting a second
  copy (which also made the shortcut look "taken by another app").
- **Read anywhere:** text selected inside Vorleser itself is read directly; on Windows the shortcut gives you a little
  more time to let go of the keys.

## 3.0.5
Smaller updates, smoother menus and better link import.

- **Smaller updates:** updates from 3.0.x no longer carry the offline voice every time – about 16 MB instead of 75 MB.
- **Links:** links like orf.at/#/stories/… now fetch the article instead of the front page.
- **Outline:** with many chapters the outline scrolls instead of squeezing the lines together.
- **Smoother:** menus and dialogs close more gently, the dictation button opens smoothly, and labels like
  "Generating 0/266" or "finished" no longer flicker in the English interface.
- **New text:** after loading a file or link, the cursor no longer keeps blinking at the start.

## 3.0.4
One field for every new text, and a smoother app everywhere – nothing jumps anymore.

- **New text, one field:** write, paste, dictate or drop a file or link into a single editor that looks like
  "Edit text". A pasted link fetches the article on its own; a link inside your text is pointed out, and you choose
  whether to read it as it is or replace the text with its content. Undo brings back whatever was replaced.
- **Dictation button:** a floating microphone in the corner of the field.
- **Calmer player:** the status line under the title is gone. Only what matters shows up as a small note above
  the player – preparing (with a switch to the offline voice), a stuck online voice or an error. It stays until
  it's resolved or you close it.
- **Smoother everywhere:** menus and dialogs close softly instead of vanishing, the progress bar glides instead of
  ticking, section numbers roll, play and pause turn into each other, and a new text flies into your library.
- **"Done" sound:** a quiet chime when preparing in advance or an export is finished (not while something is read aloud).
- **Errors:** red notes stay longer, pause while your mouse is on them and offer "Report a problem" right away.
- **Fixes:** the sleep timer no longer covers the skip buttons in narrow windows, and bookmarks can be set on
  sentences that start in the middle of a line.

## 3.0.2
Lighter and smoother: a cleaner mini player, a faster library, and playback that keeps going when you switch views.

- **Mini player:** in small windows Vorleser now shows either the full layout or the mini player – no in-between.
  The mini player also takes over from Settings and brings you back where you were when the window grows again.
  The buttons sit at the top next to the menu, and the library in the side panel is visible again.
- **Playback keeps going:** returning to the text that is playing (e.g. from Settings) no longer pauses it.
- **Play from the library:** the "…" menu of a text now starts with "Play" (or "Pause" for the one playing).
- **Offline voice only when you want it:** if the online voice is slow, Vorleser offers to switch instead of
  switching on its own.
- **Your own voice:** fixed a bug that made every section be generated three times – loud fans, no audio.
  The ambience sound no longer keeps the computer busy while nothing is playing.
- **Calmer animations:** the play button pulses once when you press it instead of the whole time; the library
  progress bar now moves in step with the player.
- **Faster:** the storage overview, the library and "Prepare in advance" are much quicker with large books, and
  exports of prepared books finish sooner.
- **Updates on Windows work again:** "Restart now" installs the update and reopens Vorleser, and "Later" installs it
  when you quit. If you use Windows with version 3.0.1 or older, please install 3.0.2 once from the website –
  after that, updates are a single click.
- **Safer updates:** if installing an update fails on the Mac, the previous version is restored; full update
  packages are verified with a checksum before they are installed.
- **Works offline and privately:** the fonts now ship with the app – no connection to Google Fonts on start.
- The mini player for selected text no longer looks see-through while a hint is shown.
- The bookmark icon no longer jumps to the previous sentence when a sentence starts mid-line.
- Words with a hyphen that wrap onto the next line no longer highlight part of the paragraph twice.
- The chapter button now sits left of the title in the top bar.

## 3.0.1
Smoother playback when the online voice is slow, a cleaner player and a compact view for small windows.

- **Online voice slow?** Playback no longer goes silent for up to 30 seconds: after a few seconds the offline voice
  reads the current section, and Vorleser switches back to your voice as soon as it responds again.
- **Cleaner player:** the title now sits in the top bar, the player shows the current chapter and one short status –
  grey when all is well, yellow while something is being prepared, red only for real errors.
- **Compact view:** in small windows, Vorleser shows just the player with a gentle animation.
- **Reference lists are read again** – nothing is skipped anymore.
- Editor: no more scrollbar that disappears by itself; the library collapses a bit earlier in narrow windows.

## 3.0.0
Vorleser 3.0: read selected text from any app, bookmarks, ambience sounds, a sleep timer – and much more.

**Listen anywhere**
- **Read selected text from any app:** select text in your browser, mail or a PDF and press **Control + Option + V**
  (Mac) or **Ctrl + Alt + V** (Windows) – a small player reads it with a live word highlight. You can change the
  shortcut in Settings › App. On the Mac it also works via right-click › Services › "Mit Vorleser vorlesen" and from
  the menu bar icon; closing the window keeps Vorleser running there.
- **Links:** paste a link to an article – Vorleser fetches just the article text.
- **Scanned PDFs:** text is now recognized locally on your computer (no internet needed), with progress and cancel.

**While listening**
- **Bookmarks:** hover to the left of a paragraph to set one, add a note (typed or dictated), find them in the
  chapter menu and export them as a text file.
- **Sleep timer:** stops at the end of a sentence and fades out gently.
- **Ambience:** soft rain, fireplace, café, forest or noise beneath the voice – optionally in the exported audiobook.
- **Recap:** after a longer break, the last two paragraphs before your spot are read again (can be turned off).
- **Weekly recap:** on Mondays, a small card shows how much you listened.
- **Search in the text** with Ctrl/⌘ + F.
- **Speed:** from 0.5× to 15× – and the export now uses the speed you choose.
- **Reference lists** ("References", "Literatur") are skipped when listening through (can be turned off).

**Better text**
- **Cleaner PDFs:** running headers, page numbers, hyphenation and footnotes are tidied up; tables are skipped with a
  short note; chapters appear where the heading really is.
- **Lists, Markdown and symbols:** list items get their own pause and look like a list; bullets, emojis, arrows and
  links are no longer read out character by character.
- **Pronunciation dictionary:** select a word and choose "Pronounce it like this …" – for German and English texts.
- **New editor:** Enter starts a new paragraph, one click makes a line a chapter heading, plus find & replace, an
  outline and "Restore original" for PDFs.

**Smaller things**
- Updated tour, right-click menu in the library, drafts are kept, files can be pasted with Ctrl/⌘ + V, "last played"
  shows the time, the window can be made smaller, and many small fixes (favorite stars, English texts, layout).
- **Windows:** installing your own voice no longer fails with "os error 448".

## 2.10.3
Clearer messages when something goes wrong – and nothing gets stuck silently anymore.

- **Clear messages:** errors now explain what happened in plain words (e.g. "No disk space left") instead of technical
  codes – in German and English
- **No more freezing:** progress for export, preparing, updates and installing your own voice keeps going after a
  short hiccup instead of stopping forever
- **Starting up:** if Vorleser takes longer to start, you see that it's starting – and after a while a card with
  **Try again**
- **Export and preparing** now always use the voice you picked; if it can't be reached, you get an honest message
  instead of an audiobook with a mixed-in backup voice
- **Import:** text files saved as "Unicode" on Windows now read correctly; protected or damaged PDFs/EPUBs get a clear
  explanation
- **Your library** still opens if a single text file is damaged; messages now also appear above open dialogs

## 2.10.2
Updates now get through even when GitHub is having trouble – and a failed update can simply be tried again.

- **Updates:** if a download fails because of a server hiccup, the app retries on its own and then takes a second
  route via GitHub's API
- **Try again:** a failed update now offers **Try again** with a clear message instead of a technical error code;
  **Later** hides it only until the next start
- **Download size:** the card says "Connecting …" first and shows the size only once it's certain – it no longer jumps
- **English interface:** update messages that still appeared in German are now translated

## 2.10.1
The word and sentence highlight now sit exactly on the text again.

- **Fix:** when the reading font finished loading after the text was shown, the highlights could sit a few pixels
  off – they now follow the font

## 2.10.0
A new look for the logo – and a fresh start button when recording your own voice.

- **New logo:** a dark tile with light bars – in the Dock, in the sidebar and on the welcome screen (in the app the
  bars follow your accent color). It no longer moves, and the Dock icon stays the same whether the app is open or not
- **Your own voice:** while recording, **Start over** discards the take and begins again right away
- **Export:** after saving, the dialog closes so you can see the confirmation
- **Player:** when the follow-along line appears, the sidebar footer grows exactly with the player
- **Safer:** only the Vorleser window can control the app – other websites can no longer reach it
- **Under the hood:** the interface is split into smaller files, and every build uses the same tested package versions

## 2.9.1
Cleaner highlighting and steadier dragging.

- **Highlighting:** the spoken sentence gets one rounded area per line – no square line starts, no overlap
- **Progress bar:** dragging no longer selects text, and clicking doesn't leave a focus ring
- **Sidebar:** the footer is as tall as the player, so their lines meet
- **Updates:** a partial update shows its small size right from the start

## 2.9.0
Every move has a direction now – and a live preview of your colors.

- **Navigation:** content moves the way the sidebar is laid out: a text further down slides in from below, Settings
  from below, New text from above; tabs slide sideways and their underline stretches; editing a text zooms in and
  back out. The old content glides away instead of vanishing
- **Settings › Appearance:** a small preview of the whole app that changes with mode and accent color
- **More room:** the player and the follow-along line are more compact; the Settings header is frosted glass and
  the content scrolls beneath it
- **Calmer sidebar:** hovering and the open text are simply shaded, like in all menus; in the voice menu the
  shading covers the whole row

## 2.8.2
A new glass look – and from now on, updates download only what changed.

- **Glass look:** the player and the bar at the top of the text are frosted glass across the full width; text and
  settings scroll behind them. Menus, tooltips, dialogs, the tour and the update card share the same glass – with
  calmer, less rounded shapes
- **Sidebar:** a glass highlight glides to the entry under the mouse, stays on the open text and presses in briefly
  when you click – edge to edge
- **Smaller updates:** instead of the whole app (~260 MB), updates now load only the changed files (usually around
  15 MB). Every other file is checked first; if anything doesn't match, the full update is downloaded as before.
  Takes effect from the next update on
- **Storage:** when the sizes are ready, the cards no longer briefly disappear and float in again – their height
  glides and only the values fade in
- **About:** the bubble at Simon's name shows GitHub and LinkedIn side by side

## 2.7.1
Smoother follow-along line, and Simon's name now leads to GitHub or LinkedIn.

- **Follow along:** the sentence line drops in from above when you leave the text and rises away when you go back;
  after dragging the progress bar there is no extra sentence change any more
- **About:** clicking "Simon Schnetzer" (Settings › App, tour) opens a small bubble with GitHub and LinkedIn
- **Expanding sections** (e.g. "What gets sent?" in "Report a problem") now open and close smoothly
- **What's new:** nothing is pre-selected when it opens

## 2.7.0
Follow along from anywhere: the spoken sentence now shows above the player – and a new "Playback" tab.

- **Follow along:** outside the text page (Settings, New text), the current sentence appears above the player with
  the gliding word marker; long sentences slide along, the next sentence rises in
- **Progress bar:** while dragging, a frame marks the target word – in the text and in the sentence above the player;
  after a paused jump the marker stays on that word instead of the first one
- **Settings › Playback:** new tab for "Generate ahead", "Highlight while reading" and the preview
- **Prepared:** the bar shows ready sections even after a gap, and the status line counts all of them
  ("… · next one still missing")
- **Player title:** "Jump to text" tooltip; not a link while you're already on the text page
- **Own voice:** the install bar no longer jumps between 97 % and 100 % at the end; favorite stars no longer flash
  while a voice is getting ready
- **Icon:** same mark as the logo in the app; on the Mac the Dock icon follows your accent color

## 2.6.0
A smoother progress bar, a "What's new" overview after every update – and Vorleser is now marked as beta.

- **Progress bar:** lands exactly where you click, can be dragged, snaps to chapter starts, shows chapter and
  section before you click, and glides to its new position instead of jumping
- **Generate ahead:** new setting (Settings › Appearance) for how much is generated in advance – minimal, normal,
  more (10 sections) or the whole text in the background; playback still starts as soon as the current section is ready
- **Voice menu:** shows for each voice how much of the current text is already generated
- **What's new:** after an update, a card shows what changed; all versions are listed under Settings › App ›
  What's new (or click "BETA")
- **Beta:** Vorleser is marked as beta in the app and on the website
- **Own voice:** a newly recorded voice briefly pulses in the list and shows "getting ready" until it can be used;
  the record dialog no longer shifts while the timer runs
- **Sidebar:** "Report a problem" now sits above "Settings"

## 2.5.4
Storage and library now always show the same state – and you can see who makes Vorleser.

- **Storage:** deleted audio no longer briefly reappears; the "prepared" bar in the sidebar now always matches
  the player
- **About Vorleser:** developer's name in Settings › App, in the tour and in "Report a problem"; copyright in the
  Finder info window and in the Windows file properties

## 2.5.3
Your own voice now reads about 2.5 times faster (Mac with Apple chip).

- **Own voice:** faster on the Mac with the same quality; the voice sample is processed only once

## 2.5.2
New versions are now announced within minutes instead of hours.

- **Updates:** the app checks for a new version every minute – no limit even with many users on the same network

## 2.5.0
New export: three clear steps to your audiobook – with progress per chapter and time remaining.

- **Export:** pick a format (with size estimate, M4B recommended) → progress per chapter with time remaining →
  finished file with "Save"
- **In the background:** "Continue in background" only closes the dialog; the library shows the progress, and a
  notice tells you when the audiobook is ready
- **Animations:** the dialog resizes smoothly; when it finishes, a check mark draws itself and a sound wave pops up

## 2.4.0
Smoother transitions – texts, player and export now move gently instead of jumping.

- **Library:** new texts visibly land at the top, deleted ones slide out (own voices too)
- **Player:** slides in from below when you open a text and out again when you edit it
- **Export:** progress fades in; when done, a check mark, a green bar and a download button that pops in
- **Update:** after "Update", the card smoothly turns into the progress bar
- **Details:** the drop zone lifts while dragging a file, the "detected" hint pops up, prepared sections fade in
  their marking, the sidebar slides in with a dimmed background in narrow windows

## 2.3.9
Vorleser is now open source – free software under GPL-3.0.

- **Open source:** source code on GitHub, linked under *Settings › App › Open Source*
- **Licenses:** the license text and notices for all bundled components ship with the app

## 2.3.8
Updates download in the background – you decide when to restart.

- **Updates:** are detected reliably right after launch (the notice sometimes appeared only after 30 minutes)
- **Update ready:** "Restart now" or "Later" – then the new version runs the next time you open Vorleser
- **Fast restart:** the new version is unpacked in advance; restarting takes under a second instead of about ten
- **Status line:** no more flickering; new text slides in briefly
- **Sidebar:** more space between "New text" and "Library"
- **Progress:** the library shows the same state as the player and updates live while you listen
- **Voices:** language, filter and search in one row

## 2.3.6
Polish: no white flash on launch, a separate "App" tab, storage loads visibly.

- **Dark mode:** the window no longer flashes white on launch, also with "Appearance: System"
- **Settings:** "Storage" and "App" are separate tabs
- **Storage:** placeholders until sizes are calculated; when reopened, the last values appear instantly
- **All prepared:** no longer looks like a button; hints match the current state
- **Sidebar:** bottom divider aligned with the player bar, "Report a problem" spelled out, search only from
  7 texts, each text's bar shows in a lighter shade what is already prepared

## 2.3.5
Tidied up: the App section in Settings, and the app no longer opens twice.

- **Settings › App:** one row per action with a short explanation, version at the top right, uninstall set apart
- **No second window:** if Vorleser is started again (e.g. a second copy of the app), it brings the existing
  window to the front instead of opening another one

## 2.3.4
New: reading and preparing keep running in the background – the player is always visible.

- **Player everywhere:** playback continues when you switch to Settings or "New text"; the player bar stays at
  the bottom, and clicking the title takes you back to the text
- **In the background (Mac):** reading continues when the window is hidden or the app isn't in front
- **Prepare in advance:** keeps running in the background (progress ring in the library, notice when done) and
  lets reading go first; cancel with its own ✕ instead of accidentally clicking the button
- **"Prepared" is consistent:** button, status line, bar and the marking in the text all show the same
- **Record own voice:** the buttons no longer shift
- **Quitting with ⌘Q:** no more background processes left running
- **Installing your own voice:** the model download starts immediately (previously "0 MB" for over a minute); it
  starts with "getting ready" instead of "slow connection"; the card no longer jumps in height

## 2.3.3
Polish: calmer animations in the tour and while installing your own voice.

- **Tour:** the hint card is in the right place from the start; spotlight and card glide more smoothly
- **Install own voice:** at the end "Almost done – setting up the voice model" instead of a seemingly endless
  download; the shimmer in the bar no longer jumps; the card dissolves at the end and the content moves up softly
- **Own voice:** recording opens right after installation; the name is only a suggestion; the new voice's preview
  is prepared in the background right away (reading takes priority)

## 2.3.2
Fixed: updates are found on the Mac again.

- **Mac:** the automatic update check had been failing since 2.1.0. If you have 2.1.0 to 2.3.1, install this
  version once by hand from the download page – after that, updates arrive automatically again.
- **Record own voice:** the text to read is fully visible without scrolling

## 2.3.1
New: Vorleser can be uninstalled directly from the app.

- **Uninstall:** Settings › Storage & App – shows what will be deleted beforehand and asks twice. Texts and own
  voices can be kept if you like.
- **Windows:** when removing via "Apps", Vorleser asks whether your data should be deleted too.

## 2.2.0
New: clean up storage selectively – per text, previews, leftovers, exports and models.

- **Storage:** overview of what takes up how much space; delete individual parts instead of only "Clear all"
- **Deleting a text** now also removes its generated audio
- **Tour:** the sample text stays in the library afterwards (even if cancelled), without copies on a repeated tour
- **Record own voice:** text in the interface language, with a Deutsch | English switch
- **Installing your own voice:** three alternating scenes for the voice model (waveform › network › speech
  bubble); the total size stays fixed at 3,060 MB
- **English interface:** numbers formatted correctly (1,404 MB instead of 1.404 MB)
- **Update check:** within a few seconds of every launch

## 2.1.0
New: report problems directly from the app, and a clearer installation of your own voice.

- **Report a problem:** bug icon at the bottom left (or Settings › Storage & App) – describe it, done.
- **Own voice:** one "Use your own voice" button; the installation now shows size, speed, time remaining and
  what's happening. Cancelling works reliably.
- **Follow along:** the word marking stays visible when the mouse is over it; no longer runs ahead with the
  offline voice.
- **Windows:** EPUB files can be imported again.
- **Updates** are found even when GitHub is receiving a lot of requests.

## 2.0.0
First desktop version for macOS (Apple chip) and Windows 10/11.

- Its own app window instead of a browser, installed with a double-click
- Own voice as an optional download directly from the app
- Automatic updates with one click

# Workspace State

I'm starting to think it would make sense to have a big obvious workspace-wide state.

- **LIVE:** actions and captures are real-time and real
- **CLIPPING:** actions and captures from the last time frame can be saved to disk
- **REPLAY:** actions are blocked, and their status changes based on the recording. captures are from the recording
- **PAUSED:** actions are still ongoing if live, data is frozen for analysis. everything is paused if on replay
- **RECORDING:** actions and captures from the session are being saved to disk

Considerations:

On replay, the buffers have to clear and other actions have to be blocked. This feels like an action, but it's too global so I feel like it should be a bigger deal and put in the window bar maybe.

Pausing during live capture is tricky because the buffer might clear out what you're currently looking at. So it feels necessary to record everything by default. This points to the helper program like we talked about (helper is open source, does all the actions and pipes the output to closed-source GUI). I don't know how capture programs prevent common problems like running out of space or running too long. This is a big can of worms maybe for later.

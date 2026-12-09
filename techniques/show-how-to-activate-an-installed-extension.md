<!-- catalog
{
  "title": "Show how to activate an installed extension",
  "summary": "Name the first command, view, or event that activates the extension and the behavior a reader should see.",
  "tasks": [
    "first-result"
  ],
  "tags": [
    "troubleshooting"
  ],
  "aliases": [
    "enable installed plugin"
  ],
  "evidence": "unverified",
  "status": "active",
  "use_when": "An extension needs activation after installation."
}
-->

# Show how to activate an installed extension

**Use when.** An extension needs activation after installation.

**Reader task.** First result and recovery.

**Problem.** A successful extension installation may not activate the capability the reader expects to use.

**Practice.** Name the first command, view, or event that activates the extension and the behavior a reader should see. VS Code distinguishes installing an extension from activating it on a matching event.

**Example (illustrative).** After installing the plugin, enable it in the editor and confirm the command appears.

**Limits.** State the actual activation trigger and supported host version. Distinguish installation, activation and successful behavior.

**Result to check.** A fresh install can activate the plugin and see the documented success cue.

**Evidence.** Research reference. Run the reader check on the target project before relying on the documented outcome.

**Research references.** [VS Code extension anatomy](https://code.visualstudio.com/api/get-started/extension-anatomy) · [Activation events](https://code.visualstudio.com/api/references/activation-events)

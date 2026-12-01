"use strict";

// App-only: tracker.html never loads this controller. All requests use the local token API.
window.ClawshotUpdates = (() => {
  let state, request, timer, revision = 0;
  const el = (id) => document.getElementById(id);
  function render(next) {
    state = next;
    el("release-update-toggle").checked = state.consent === true;
    el("release-update-toggle").indeterminate = state.consent === null;
    el("release-update-status").textContent = state.forced_off
      ? "Checks are forced off by CLAWSHOT_NO_UPDATE_CHECK. Your choice is remembered."
      : state.consent === null
        ? "Not answered. No checks are made."
        : state.consent ? "On · at most once a day." : "Off · no checks are made.";
    const release = state.release;
    el("release-banner").hidden = !release;
    if (release) {
      el("release-version").textContent = release.version;
      el("release-link").href = release.url;
    }
    if (state.warning) {
      el("preferences-warning").textContent = state.warning;
      el("preferences-warning").hidden = false;
    }
    clearTimeout(timer);
    if (state.checking) timer = setTimeout(refresh, 300);
  }
  async function refresh() {
    const current = revision;
    try {
      const next = await request("updates");
      if (current === revision) render(next);
    } catch { /* Server stopped: no update error UI. */ }
  }
  async function choose(enabled) {
    const previous = state;
    ++revision;
    clearTimeout(timer);
    if (!enabled) render({ ...state, consent: false, checking: false, release: null });
    const controls = ["release-update-toggle", "release-consent-yes", "release-consent-no"];
    controls.forEach((id) => { el(id).disabled = true; });
    el("release-consent-error").textContent = "";
    try {
      render(await request("updates/consent", { enabled }));
      el("release-consent-dialog").close();
    } catch {
      render(previous);
      const message = "Could not save this choice. Please try again.";
      el("release-consent-error").textContent = message;
      el("release-update-status").textContent = message;
    } finally {
      controls.forEach((id) => { el(id).disabled = false; });
    }
  }
  function start(initial, api) {
    request = api;
    render(initial);
    el("release-update-toggle").addEventListener("change", () => choose(el("release-update-toggle").checked));
    el("release-consent-yes").addEventListener("click", () => choose(true));
    el("release-consent-no").addEventListener("click", () => choose(false));
    el("release-consent-dialog").addEventListener("cancel", (event) => event.preventDefault());
    el("release-dismiss").addEventListener("click", async () => {
      if (!state.release) return;
      const current = ++revision;
      clearTimeout(timer);
      el("release-dismiss").disabled = true;
      try {
        const next = await request("updates/dismiss", { version: state.release.version });
        if (current === revision) render(next);
      } catch {
        if (current === revision) render(state); // A stopped server cannot persist dismissal.
      }
      finally { el("release-dismiss").disabled = false; }
    });
    if (state.consent === null) el("release-consent-dialog").showModal();
    else if (state.consent && !state.forced_off) {
      const current = revision;
      request("updates/start", {}).then((next) => {
        if (current === revision) render(next);
      }).catch(() => {});
    }
  }
  return { start };
})();

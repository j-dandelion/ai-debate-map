// Shared lists used by queue.js and scorecard.js.
// Topics where figures go stale fast: re-check after 3 months instead of 6.
exports.FAST = new Set(["jobs", "career", "bubble", "energy", "water", "copy", "wealth", "capture", "agi", "wall", "slowing", "fakes", "trust", "open", "xrisk"]);
// Months since a move's evidence was last checked ("checked": "YYYY-MM").
exports.age = (n, now = new Date()) => { const [y, m] = (n.checked || "0-0").split("-").map(Number); return (now.getFullYear() - y) * 12 + now.getMonth() + 1 - m; };

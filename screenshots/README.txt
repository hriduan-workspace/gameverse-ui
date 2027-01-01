Screenshot status, 1 January 2027.

Attempted: /opt/meta-chromium/chrome --headless=new --screenshot against the local home page.
Result: Chrome refused to start. Error: Hatch WebGL domain policy is required for browser startup.
No other headless renderer exists on this machine. Firefox, wkhtmltoimage, cutycapt, weasyprint all absent.
No screenshot evidence exists for this checkpoint. Nothing here is faked.
Visual verification still needs a real browser pass after deployment.
Structural verification stands on tests/run_tests.py instead: routes, module order,
contrast ratios, responsive breakpoints, link resolution, base URL switching.

Retry, 1 January 2027 evening: headless Chrome retried with no-sandbox plus
disable-gpu flags against the local home page. Same refusal. Same policy error.
Audit fallback: CSS inspection at 360, 768, 1280, 1600, 1920 widths plus
automated overflow, clamp, object-fit, table-scroll guard tests in the suite.

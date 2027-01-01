Screenshot status, 1 January 2027.

Attempted: /opt/meta-chromium/chrome --headless=new --screenshot against the local home page.
Result: Chrome refused to start. Error: Hatch WebGL domain policy is required for browser startup.
No other headless renderer exists on this machine. Firefox, wkhtmltoimage, cutycapt, weasyprint all absent.
No screenshot evidence exists for this checkpoint. Nothing here is faked.
Visual verification still needs a real browser pass after deployment.
Structural verification stands on tests/run_tests.py instead: routes, module order,
contrast ratios, responsive breakpoints, link resolution, base URL switching.

import logging
LOG = logging.getLogger(__name__)

FLAG = "_selenium_highlight_installed"

class Highlighter:
    @staticmethod
    def inject_highlight_js(driver, hover_duration_ms: int = 250, click_duration_ms: int = 300):
        try:
            already = driver.execute_script(
                "return window.hasOwnProperty(arguments[0]) ? window[arguments[0]] : false;", FLAG
            )
            if already:
                return
            js = f"""(function() {{
              try {{
                var style = document.createElement('style');
                style.type = 'text/css';
                style.id = 'selenium-highlight-style';
                style.appendChild(document.createTextNode(
                  '.selenium-hover-highlight{{ outline: 3px solid rgba(255,165,0,0.95) !important; background-color: rgba(255,255,0,0.08) !important; }} ' +
                  '.selenium-click-highlight{{ outline: 3px solid rgba(0,200,0,0.95) !important; background-color: rgba(0,255,0,0.06) !important; }}'
                ));
                document.head.appendChild(style);

                function flashClass(el, cls, timeout) {{
                  try {{
                    if (!el) return;
                    clearTimeout(el.__selenium_highlight_timeout);
                    el.classList.add(cls);
                    el.__selenium_highlight_timeout = setTimeout(function() {{
                      try {{ el.classList.remove(cls); }} catch(e){{}}
                    }}, timeout);
                  }} catch(e){{}}
                }}

                document.addEventListener('mouseover', function(e) {{
                  flashClass(e.target, 'selenium-hover-highlight', {hover_duration_ms});
                }}, true);

                document.addEventListener('click', function(e) {{
                  flashClass(e.target, 'selenium-click-highlight', {click_duration_ms});
                }}, true);

                window['{FLAG}'] = true;
                window.__removeSeleniumHighlight = function() {{
                  try {{ var s = document.getElementById('selenium-highlight-style'); if (s) s.parentNode.removeChild(s); window['{FLAG}'] = false; }} catch(e){{}}
                }};
              }} catch(err) {{ }}
            }})();"""
            driver.execute_script(js)
        except Exception:
            LOG.exception("Failed to inject highlight JS")

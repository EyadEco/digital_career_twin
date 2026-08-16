# =========================================================
# COLORS
# =========================================================

GOLD = "#00ccff"
BLUE = "#209dd7"
PURPLE = "#753991"

# =========================================================
# EXAMPLE QUESTIONS
# =========================================================

EXAMPLES = [
    "Tell me about your background and experience.",
    "What kinds of projects are you working on now?",
    "What are your strongest technical skills?",
    "How can I get in touch with you?",
]

CSS = """
/* =========================================================
   ROOT VARIABLES
   ========================================================= */

:root {
  --twin-gold: #ecad0a;
  --twin-blue: #209dd7;
  --twin-purple: #753991;

  --twin-bg: #0d0d10;
  --twin-surface: #16161b;
  --twin-surface-2: #1c1c22;

  --twin-border: #2a2a32;
  --twin-border-strong: #3a3a44;

  --twin-text: #ececef;
  --twin-muted: #8c8c95;
}


/* =========================================================
   LIGHT MODE
   ========================================================= */

body:not(.dark) {
  --twin-bg: #f4f4f6;
  --twin-surface: #ffffff;
  --twin-surface-2: #ededf0;

  --twin-border: #dcdce2;
  --twin-border-strong: #b8b8c0;

  --twin-text: #1a1a20;
  --twin-muted: #6a6a72;
}


/* =========================================================
   GLOBAL
   ========================================================= */

html,
body,
gradio-app {
  width: 100% !important;
  height: 100% !important;

  margin: 0 !important;
  padding: 0 !important;

  background: var(--twin-bg) !important;

  overflow: hidden !important;
}


body {
  color: var(--twin-text) !important;
}


/* Hide Gradio footer / API elements */

footer,
.built-with,
.show-api,
.api-docs {
  display: none !important;
}


/* =========================================================
   MAIN GRADIO CONTAINER
   ========================================================= */

.gradio-container {
  width: 100vw !important;
  max-width: none !important;

  height: 100vh !important;
  min-height: 100vh !important;

  margin: 0 !important;

  padding: 20px 24px 20px !important;

  background: var(--twin-bg) !important;

  color: var(--twin-text) !important;

  font-family:
    'Inter',
    -apple-system,
    BlinkMacSystemFont,
    'Segoe UI',
    sans-serif !important;

  box-sizing: border-box !important;

  display: flex !important;
  flex-direction: column !important;

  overflow: hidden !important;
}


/* =========================================================
   GRADIO INTERNAL CONTAINERS
   ========================================================= */

.gradio-container .main,
.gradio-container .contain,
.gradio-container .wrap {
  width: 100% !important;
  max-width: none !important;
  min-width: 0 !important;

  box-sizing: border-box !important;
}


.gradio-container * {
  min-width: 0;
  box-sizing: border-box;
}


/* =========================================================
   TITLE
   ========================================================= */

.gradio-container h1 {
  flex-shrink: 0 !important;

  color: var(--twin-text) !important;

  font-size: 26px !important;
  font-weight: 700 !important;

  letter-spacing: -0.02em !important;

  border-left: 3px solid var(--twin-gold);

  padding-left: 12px !important;

  margin: 0 0 14px 0 !important;

  text-align: left !important;
}


/* =========================================================
   SHARP CORNERS
   ========================================================= */

.chatbot,
.chatbot *,
.block,
.form,
button,
input,
textarea,
.examples button {
  border-radius: 0 !important;
}


/* =========================================================
   REMOVE DEFAULT BLOCK STYLING
   ========================================================= */

.block,
.form {
  background: transparent !important;

  box-shadow: none !important;
}


/* =========================================================
   CHATBOT LABEL / HEADER
   ========================================================= */

.chatbot > .block-label,
.chatbot > label,
.chatbot .label-wrap,
.chatbot .block-label,
.chatbot > .label-container {
  display: none !important;
}


/* =========================================================
   FULL-SCREEN CHATBOT
   ========================================================= */

.chatbot,
.chatbot.block {
  width: 100% !important;

  /*
     The chatbot fills all remaining vertical space.
  */
  flex: 1 1 auto !important;

  height: auto !important;

  min-height: 0 !important;

  background: var(--twin-surface) !important;

  border: 1px solid var(--twin-border) !important;

  box-shadow: none !important;

  overflow-y: auto !important;
  overflow-x: hidden !important;

  box-sizing: border-box !important;
}


/* Chatbot placeholder */

.chatbot .placeholder,
.chatbot .placeholder * {
  color: var(--twin-muted) !important;
}


/* =========================================================
   MESSAGE ROWS
   ========================================================= */

.message-row,
.message-row > div,
.message-row .role,
.message-wrap,
.bubble-wrap {
  background: transparent !important;

  border: 0 !important;

  box-shadow: none !important;
}


/* =========================================================
   MESSAGE BUBBLES
   ========================================================= */

.message-row .message,
.message-row .message-bubble,
.message-row .bubble {
  border: 0 !important;

  box-shadow: none !important;

  padding: 6px 10px !important;

  font-size: 14px !important;

  line-height: 1.55 !important;
}


/* =========================================================
   USER MESSAGE
   ========================================================= */

.message-row.user-row .message,
.message-row.user-row .message-bubble,
.message-row.user-row .bubble,
.message-row[data-role="user"] .message,
.message-row[data-role="user"] .message-bubble {
  background: var(--twin-blue) !important;

  color: #ffffff !important;
}


/* =========================================================
   ASSISTANT MESSAGE
   ========================================================= */

.message-row.bot-row .message,
.message-row.bot-row .message-bubble,
.message-row.bot-row .bubble,
.message-row[data-role="assistant"] .message,
.message-row[data-role="assistant"] .message-bubble {
  background: var(--twin-surface-2) !important;

  color: var(--twin-text) !important;
}


/* =========================================================
   ASSISTANT PURPLE STRIPE
   ========================================================= */

.message-row.bot-row .message,
.message-row.bot-row .bubble,
.message-row.bot-row .message-bubble,
.message-row[data-role="assistant"] .message,
.message-row[data-role="assistant"] .bubble,
.message-row[data-role="assistant"] .message-bubble {
  border-left: 2px solid var(--twin-purple) !important;
}


/* Remove nested stripes */

.message-row.bot-row .message .message,
.message-row.bot-row .message .bubble,
.message-row.bot-row .message .message-bubble,
.message-row.bot-row .bubble .message,
.message-row.bot-row .bubble .bubble,
.message-row.bot-row .bubble .message-bubble,
.message-row.bot-row .message-bubble .message,
.message-row.bot-row .message-bubble .bubble,
.message-row.bot-row .message-bubble .message-bubble,
.message-row[data-role="assistant"] .message .message,
.message-row[data-role="assistant"] .message .bubble,
.message-row[data-role="assistant"] .message .message-bubble,
.message-row[data-role="assistant"] .bubble .message,
.message-row[data-role="assistant"] .bubble .bubble,
.message-row[data-role="assistant"] .bubble .message-bubble,
.message-row[data-role="assistant"] .message-bubble .message,
.message-row[data-role="assistant"] .message-bubble .bubble,
.message-row[data-role="assistant"] .message-bubble .message-bubble {
  border-left: 0 !important;
}


/* =========================================================
   MESSAGE TEXT
   ========================================================= */

.message-row .message p,
.message-row .message-bubble p,
.message-row .bubble p,
.message-row .prose p {
  font-size: 14px !important;

  line-height: 1.55 !important;

  margin: 0 0 8px !important;

  color: inherit !important;
}


.message-row .message p:last-child,
.message-row .message-bubble p:last-child,
.message-row .bubble p:last-child,
.message-row .prose p:last-child {
  margin-bottom: 0 !important;
}


/* =========================================================
   REMOVE INTERNAL MESSAGE STYLING
   ========================================================= */

.message-row .message *,
.message-row .message-bubble *,
.message-row .bubble * {
  background: transparent !important;

  border-color: transparent !important;

  box-shadow: none !important;

  color: inherit !important;
}


/* Links */

.message-row .message a,
.message-row .message-bubble a,
.message-row .bubble a {
  color: var(--twin-gold) !important;

  text-decoration: underline;
}


/* =========================================================
   INPUT SECTION
   ========================================================= */

.input-row,
.gr-input-row,
.chat-input-row,
form[class*="input"] {

  width: 100% !important;

  flex-shrink: 0 !important;

  display: flex !important;

  flex-direction: row !important;

  align-items: flex-end !important;

  gap: 8px !important;

  margin-top: 12px !important;

  box-sizing: border-box !important;
}


/* =========================================================
   TEXTAREA
   ========================================================= */

textarea {

  width: 100% !important;

  min-height: 48px !important;

  max-height: 220px !important;

  padding: 12px 14px !important;

  background: var(--twin-surface) !important;

  border: 1px solid var(--twin-border) !important;

  color: var(--twin-text) !important;

  font-family:
    'Inter',
    -apple-system,
    BlinkMacSystemFont,
    sans-serif !important;

  font-size: 14px !important;

  line-height: 1.5 !important;

  resize: none !important;

  overflow-y: auto !important;

  box-sizing: border-box !important;

  transition:
    border-color 0.12s ease,
    box-shadow 0.12s ease !important;
}


/* Textarea focus */

textarea:focus {

  border-color: var(--twin-gold) !important;

  outline: none !important;

  box-shadow:
    0 0 0 1px var(--twin-gold) !important;
}


/* Placeholder */

textarea::placeholder {
  color: var(--twin-muted) !important;
}


/* =========================================================
   NORMAL INPUT
   ========================================================= */

input[type="text"] {

  background: var(--twin-surface) !important;

  border: 1px solid var(--twin-border) !important;

  color: var(--twin-text) !important;

  font-family:
    'Inter',
    -apple-system,
    BlinkMacSystemFont,
    sans-serif !important;

  font-size: 14px !important;

  padding: 12px 14px !important;

  min-height: 48px !important;

  box-sizing: border-box !important;
}


input[type="text"]:focus {

  border-color: var(--twin-gold) !important;

  outline: none !important;

  box-shadow:
    0 0 0 1px var(--twin-gold) !important;
}


/* =========================================================
   ALL BUTTONS
   ========================================================= */

button {

  font-family:
    'JetBrains Mono',
    'SF Mono',
    Menlo,
    monospace !important;

  letter-spacing: 0.12em !important;

  text-transform: uppercase !important;

  font-size: 11px !important;

  font-weight: 600 !important;

  border: 1px solid var(--twin-border) !important;

  background: transparent !important;

  color: var(--twin-text) !important;

  padding: 0 16px !important;

  min-height: 48px !important;

  align-self: flex-end !important;

  display: inline-flex !important;

  align-items: center !important;

  justify-content: center !important;

  cursor: pointer !important;

  transition:
    background 0.12s ease,
    color 0.12s ease,
    border-color 0.12s ease !important;
}


button:hover {

  border-color: var(--twin-gold) !important;

  color: var(--twin-gold) !important;
}


/* =========================================================
   SEND BUTTON
   ========================================================= */

button.primary,
button[variant="primary"],
button.submit,
button.submit-button,
.submit-button,
button.lg.primary {

  flex-shrink: 0 !important;

  width: 52px !important;

  min-width: 52px !important;

  height: 48px !important;

  min-height: 48px !important;

  padding: 0 !important;

  align-self: flex-end !important;

  background: var(--twin-gold) !important;

  border: 1px solid var(--twin-gold) !important;

  color: #111111 !important;

  display: inline-flex !important;

  align-items: center !important;

  justify-content: center !important;
}


button.primary:hover,
button.submit:hover,
button.submit-button:hover,
.submit-button:hover,
button.lg.primary:hover {

  background: #ffc320 !important;

  border-color: #ffc320 !important;

  color: #111111 !important;
}


/* =========================================================
   SEND ICON
   ========================================================= */

button.submit svg,
button.submit-button svg,
.submit-button svg,
button.primary svg,
button[variant="primary"] svg {

  width: 18px !important;

  height: 18px !important;

  margin: 0 !important;

  display: block !important;

  color: #111111 !important;

  fill: currentColor !important;

  stroke: currentColor !important;
}


/* =========================================================
   EXAMPLES
   ========================================================= */

.examples,
.examples-holder,
[data-testid="examples"] {

  flex-shrink: 0 !important;

  background: transparent !important;

  padding: 0 !important;

  margin-top: 14px !important;
}


.examples table,
.examples-table {

  background: transparent !important;

  border: 0 !important;
}


.examples button,
.example,
.examples td button,
[data-testid="examples"] button {

  background: var(--twin-surface) !important;

  border: 1px solid var(--twin-border) !important;

  color: var(--twin-text) !important;

  text-transform: none !important;

  letter-spacing: 0 !important;

  font-family:
    'Inter',
    -apple-system,
    BlinkMacSystemFont,
    sans-serif !important;

  font-size: 13px !important;

  font-weight: 400 !important;

  padding: 10px 14px !important;

  text-align: left !important;

  min-height: 0 !important;

  align-self: auto !important;

  display: inline-block !important;
}


.examples button:hover,
.example:hover,
[data-testid="examples"] button:hover {

  border-color: var(--twin-blue) !important;

  color: var(--twin-blue) !important;

  background: var(--twin-surface) !important;
}


/* =========================================================
   ICON BUTTONS
   ========================================================= */

.icon-button,
.chatbot .icon-button {

  color: var(--twin-muted) !important;

  background: transparent !important;

  border: 0 !important;

  min-height: 0 !important;

  align-self: auto !important;

  padding: 4px !important;

  display: inline-flex !important;

  align-items: center !important;

  justify-content: center !important;
}


.icon-button:hover,
.chatbot .icon-button:hover {

  color: var(--twin-gold) !important;
}


/* =========================================================
   SCROLLBAR
   ========================================================= */

::-webkit-scrollbar {

  width: 10px;

  height: 10px;
}


::-webkit-scrollbar-track {

  background: var(--twin-bg);
}


::-webkit-scrollbar-thumb {

  background: var(--twin-border-strong);
}


::-webkit-scrollbar-thumb:hover {

  background: var(--twin-purple);
}


/* =========================================================
   TEXT SELECTION
   ========================================================= */

::selection {

  background: var(--twin-gold);

  color: #111111;
}


/* =========================================================
   MOBILE
   ========================================================= */

@media (max-width: 640px) {

  .gradio-container {

    padding: 12px !important;
  }


  .gradio-container h1 {

    font-size: 22px !important;

    margin-bottom: 10px !important;
  }


  .input-row,
  .gr-input-row,
  .chat-input-row,
  form[class*="input"] {

    gap: 5px !important;

    margin-top: 8px !important;
  }


  textarea {

    max-height: 160px !important;
  }


  button.primary,
  button[variant="primary"],
  button.submit,
  button.submit-button,
  .submit-button,
  button.lg.primary {

    width: 48px !important;

    min-width: 48px !important;

    height: 48px !important;
  }
}
"""
JS = """
() => {

    /* =====================================================
       AUTO GROW TEXTAREA
       ===================================================== */

    const setupTextarea = (area) => {

        if (!area || area.dataset.twinAutoGrow) {
            return;
        }

        area.dataset.twinAutoGrow = "1";


        const resize = () => {

            /*
             * Reset height first so the textarea
             * can shrink when text is deleted.
             */

            area.style.height = "auto";


            /*
             * Calculate required height.
             */

            const requiredHeight = area.scrollHeight;


            /*
             * Keep the textarea between
             * 48px and 220px.
             */

            const minHeight = 48;
            const maxHeight = 220;


            const newHeight = Math.min(
                Math.max(requiredHeight, minHeight),
                maxHeight
            );


            area.style.height = `${newHeight}px`;


            /*
             * Enable scrolling once the
             * maximum height is reached.
             */

            if (requiredHeight > maxHeight) {

                area.style.overflowY = "auto";

            } else {

                area.style.overflowY = "hidden";

            }

        };


        /*
         * Resize whenever the user types.
         */

        area.addEventListener("input", resize);


        /*
         * Initial resize.
         */

        setTimeout(resize, 50);

    };


    /* =====================================================
       WATCH TEXTAREAS
       ===================================================== */

    const scan = () => {

        document
            .querySelectorAll("textarea")
            .forEach(setupTextarea);

    };


    /*
     * Initial scan.
     */

    scan();


    /*
     * Gradio can dynamically create/recreate
     * the textarea, so keep watching the page.
     */

    new MutationObserver(scan).observe(
        document.body,
        {
            childList: true,
            subtree: true
        }
    );


    /* =====================================================
       FOCUS INPUT
       ===================================================== */

    const focusInput = () => {

        const areas = document.querySelectorAll("textarea");

        if (areas.length) {

            const area = areas[areas.length - 1];

            area.focus();

            /*
             * Put cursor at the end.
             */

            const length = area.value.length;

            area.setSelectionRange(length, length);
        }
    };


    setTimeout(focusInput, 300);


    /* =====================================================
       REFOCUS AFTER RESPONSE
       ===================================================== */

    const watchTextarea = (area) => {

        if (!area || area.dataset.twinWatched) {
            return;
        }

        area.dataset.twinWatched = "1";


        let wasDisabled =
            area.disabled ||
            area.readOnly;


        new MutationObserver(() => {

            const isDisabled =
                area.disabled ||
                area.readOnly;


            /*
             * Gradio disables the textarea while
             * the assistant is generating.
             *
             * When it becomes enabled again,
             * focus it automatically.
             */

            if (wasDisabled && !isDisabled) {

                setTimeout(() => {

                    area.focus();

                    const length = area.value.length;

                    area.setSelectionRange(
                        length,
                        length
                    );

                }, 50);

            }


            wasDisabled = isDisabled;

        }).observe(
            area,
            {
                attributes: true,
                attributeFilter: [
                    "disabled",
                    "readonly"
                ]
            }
        );

    };


    /*
     * Watch all current textareas.
     */

    document
        .querySelectorAll("textarea")
        .forEach(watchTextarea);

}
"""

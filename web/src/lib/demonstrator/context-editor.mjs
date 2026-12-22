export function createContextEditor(root, { confirmLabel, cancelLabel }) {
  const document = root.ownerDocument;
  const window = document.defaultView;
  const dialog = document.createElement('dialog');
  dialog.className = 'pt4-context-editor';
  dialog.setAttribute('aria-labelledby', 'pt4-context-editor-title');
  dialog.innerHTML = `<form>
    <h4 id="pt4-context-editor-title"></h4>
    <div data-editor-fields></div>
    <p data-editor-feedback role="status" aria-live="polite"></p>
    <div class="pt4-buttons">
      <button type="submit" class="pt4-primary" data-editor-confirm></button>
      <button type="button" data-editor-cancel></button>
    </div>
  </form>`;
  root.append(dialog);
  const form = dialog.querySelector('form');
  const fields = dialog.querySelector('[data-editor-fields]');
  const feedback = dialog.querySelector('[data-editor-feedback]');
  const confirm = dialog.querySelector('[data-editor-confirm]');
  const cancel = dialog.querySelector('[data-editor-cancel]');
  cancel.textContent = cancelLabel;
  let current;
  let saving = false;
  let anchorRect;

  function position() {
    const rect = anchorRect;
    const anchored =
      rect && window.innerWidth >= 768 && rect.bottom > 0 && rect.top < window.innerHeight;
    dialog.toggleAttribute('data-anchored', Boolean(anchored));
    if (!anchored) return;
    const { width, height } = dialog.getBoundingClientRect();
    const clamp = (value, limit) => Math.round(Math.max(12, Math.min(value, limit - 12)));
    const nextTo = rect.right + width + 20 <= window.innerWidth;
    const before = rect.left - width >= 20;
    const below = rect.bottom + height + 20 <= window.innerHeight;
    const left = clamp(
      nextTo ? rect.right + 8 : before ? rect.left - width - 8 : rect.left,
      window.innerWidth - width,
    );
    const top = clamp(
      nextTo || before ? rect.top : below ? rect.bottom + 8 : rect.top - height - 8,
      window.innerHeight - height,
    );
    dialog.style.setProperty('--pt4-editor-left', left + 'px');
    dialog.style.setProperty('--pt4-editor-top', top + 'px');
    dialog.style.setProperty('--pt4-editor-height', height + 'px');
  }
  const measured = new window.ResizeObserver(position);

  function report(message = '', error = false) {
    feedback.textContent = message;
    feedback.toggleAttribute('data-error', error);
  }

  function values() {
    const data = new window.FormData(form);
    return current.collect?.(data) ?? Object.fromEntries(data);
  }

  function preview() {
    try {
      const result = current.preview(values());
      report(result.message);
      confirm.disabled = !result.canConfirm;
    } catch (error) {
      report(current.error(error), true);
      confirm.disabled = true;
    }
  }

  function close() {
    const editor = current;
    if (!editor) return;
    current = undefined;
    anchorRect = undefined;
    measured.disconnect();
    window.removeEventListener('resize', position);
    dialog.close();
    editor.closed();
    const target = editor.anchor();
    if (target?.getClientRects().length) target.focus({ preventScroll: true });
    else root.querySelector('[data-region="work"] h4')?.focus({ preventScroll: true });
  }

  form.addEventListener('change', preview);
  form.addEventListener(
    'invalid',
    (event) => {
      const section = event.target.closest('details');
      if (section) section.open = true;
    },
    true,
  );
  form.addEventListener('submit', async (event) => {
    event.preventDefault();
    if (!current || saving || confirm.disabled) return;
    saving = true;
    confirm.disabled = true;
    cancel.disabled = true;
    try {
      await current.commit(values());
      close();
    } catch (error) {
      report(current.error(error), true);
      confirm.disabled = error.message === 'STALE_RESULT';
    } finally {
      saving = false;
      cancel.disabled = false;
    }
  });
  cancel.addEventListener('click', close);
  dialog.addEventListener('cancel', (event) => {
    event.preventDefault();
    if (!saving) close();
  });

  return {
    open(editor) {
      if (current) return;
      current = editor;
      anchorRect = editor.anchor()?.getBoundingClientRect();
      dialog.querySelector('h4').textContent = editor.title;
      confirm.textContent = editor.confirmLabel ?? confirmLabel;
      if (typeof editor.fields === 'string') fields.innerHTML = editor.fields;
      else fields.replaceChildren(editor.fields);
      dialog.showModal();
      preview();
      position();
      measured.observe(dialog);
      const focus =
        fields.querySelector('[data-editor-focus]') ??
        [...fields.querySelectorAll('input:not([type="hidden"]), select, textarea')].find(
          (field) => !field.closest('[hidden]') && field.getClientRects().length,
        );
      focus?.focus({ preventScroll: true });
      window.addEventListener('resize', position);
    },
  };
}

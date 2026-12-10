# AUREALIS Matrix Design Standard

Status: default visual direction for new, not-yet-user-specified Gauß / ULTIMA project websites and applications.

## Visual language
- Futuristic dark interface with soft, flowing curves and rounded geometry.
- Inspired by the usability patterns of console system dashboards and conversational AI interfaces; do not copy proprietary artwork, logos, or exact layouts.
- Deep navy/charcoal surfaces, restrained cyan and warm-gold accents, subtle gradients, soft glows, clear typography, high contrast.
- Responsive, accessible controls; motion should be subtle and respect reduced-motion preferences.

## Navigation and desktop model
- Persistent, collapsible program rail with grouped sub-items for ULTIMA administration, AUREALIS, developer tools, hosting, commerce, bots, creative projects, and personal utilities.
- A desktop workspace with multiple open module tabs/windows, close/reopen behavior, and clear active state.
- Every app entry must use a verified URL and correct project/account boundary. Unknown URLs are not to be invented.
- Each major function may have its own specialized assistant entry, but an assistant label is not a claim that a working AI backend exists.

## Project and data boundaries
- Preserve existing project identities, databases, credentials, customer records, payment boundaries, and access controls.
- Do not merge private shops or isolated projects into a shared data plane without explicit approval.
- Never expose secrets in browser code or local storage.

## Implementation honesty
- A web/PWA desktop is not a new kernel or native operating system.
- Browser tabs cannot directly control the OS terminal. Terminal, local models, cross-device sync, and native integrations require separately installed, permissioned services.
- Mark planned or disconnected AI features as planned/disconnected until a real backend is connected and tested.
- Verify builds, workflows, URLs, and deployments before claiming completion.

## Adoption
Apply this standard by default to new websites and apps that have not already been given a distinct design by the user. Existing explicitly branded designs remain unchanged unless the user asks for a redesign.

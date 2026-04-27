# Design System Document: High-End Editorial Wealth Management

## 1. Overview & Creative North Star
The **Creative North Star** for this design system is **"The Sovereign Steward."** 

In the world of premium wealth management, we must balance the unwavering authority of a global institution with the bespoke, quiet empathy of a private concierge. This system moves away from the "cluttered dashboard" aesthetic of traditional banking. Instead, it adopts a **High-End Editorial** approach: using aggressive white space, intentional asymmetry, and a sophisticated tonal hierarchy to guide the user’s eye. 

We break the "template" look by treating the interface as a series of curated layers. Rather than boxing information in, we let the typography breathe and use structural depth to imply security and precision.

---

## 2. Colors: Tonal Depth & The No-Line Rule
The palette is rooted in the heritage of deep red and charcoal, but its execution is modern and airy.

### The "No-Line" Rule
To achieve a premium, seamless feel, **designers are prohibited from using 1px solid borders for sectioning.** Structural boundaries must be defined solely through:
1.  **Background Color Shifts:** Placing a `surface-container-lowest` (#ffffff) card on a `surface-container-low` (#f6f3f2) background.
2.  **Tonal Transitions:** Using subtle shifts in the surface hierarchy to define functional areas.

### Surface Hierarchy & Nesting
Treat the UI as a physical desk of fine stationery. 
*   **Base Layer:** `surface` (#fbf9f8) – The canvas for the entire application.
*   **Nesting:** Use `surface-container-low` for large content areas and `surface-container-lowest` (pure white) for the most interactive, high-priority cards. This "stacking" creates natural depth without visual noise.

### Signature Textures & Glass
*   **The Signature Gradient:** For primary CTAs and hero states, use a subtle linear gradient from `primary` (#ad000b) to `primary_container` (#db0011). This prevents the red from feeling "flat" or "alarming" and gives it a metallic, premium sheen.
*   **Glassmorphism:** Use for floating navigation bars or overlays. Apply `surface` at 80% opacity with a `20px` backdrop blur. This ensures the high-trust red and charcoal tones bleed through softly, maintaining context.

---

## 3. Typography: The Editorial Voice
We use **Inter** not as a utility, but as a design statement. 

*   **Display & Headlines:** Use `display-lg` (3.5rem) and `headline-lg` (2rem) to create clear entry points. Headlines should have tight letter-spacing (-0.02em) to feel authoritative and "locked-in."
*   **Body Copy:** Use `body-lg` (1rem) for investment insights and `body-md` (0.875rem) for data. Increase line-height to 1.6 to ensure an empathetic, easy-to-read flow.
*   **Intentional Asymmetry:** Align major headlines to the far left, leaving significant white space to the right. This "editorial" layout suggests confidence—we don’t need to fill every pixel to prove value.

---

## 4. Elevation & Depth: Tonal Layering
Traditional drop shadows are often a crutch for poor layout. This system prioritizes **Tonal Layering**.

*   **The Layering Principle:** Depth is achieved by "stacking" surface tokens. A `surface-container-lowest` card sitting on `surface-container-low` creates a soft, natural lift.
*   **Ambient Shadows:** When a floating element (like a modal) is required, use an extra-diffused shadow: `0px 12px 32px rgba(27, 28, 28, 0.06)`. The shadow color is a tinted version of `on-surface` (#1b1c1c), mimicking natural light.
*   **The Ghost Border:** If a border is required for accessibility in complex data visualizations, use the `outline-variant` (#e8bcb6) at **15% opacity**. Never use a 100% opaque border.

---

## 5. Components: Precision & Minimalist Luxury

### Buttons
*   **Primary:** Deep Red gradient (from `#ad000b` to `#db0011`) with `on_primary` (#ffffff) text. Use `md` (0.375rem) roundedness.
*   **Secondary:** `surface-container-highest` background with `on_surface` text. No border.
*   **Tertiary:** Text-only in `primary`, using a `4px` bottom-aligned "accent bar" that appears only on hover.

### Cards & Lists
*   **Cards:** Use `surface-container-lowest` with `xl` (0.75rem) corners. **Strictly no dividers.** Use 32px of internal padding to separate content.
*   **Lists:** Forbid the use of divider lines. Separate list items with 12px of vertical white space. On hover, the background should shift to `surface-container-high`.

### Input Fields
*   **Design:** Use a "minimalist underline" or "soft-fill" approach. Avoid heavy boxes.
*   **States:** The focus state should utilize a 2px `primary` bottom border and a subtle `surface-container-highest` background fill.
*   **Error State:** Use the `error` (#ba1a1a) token for text only, never for a full-box glow.

### Additional Premium Components
*   **The Portfolio Insight Chip:** A wide, `lg` (0.5rem) rounded chip using `tertiary_fixed` (#d8e2ff) backgrounds for positive growth metrics, conveying stability and "blue-chip" trust.
*   **Relationship Manager "Glass" Card:** A floating contact card using the glassmorphism rule, pinned to the bottom right for empathetic, always-available support.

---

## 6. Do's and Don'ts

### Do
*   **Do** use asymmetrical margins to create a sense of bespoke "curation."
*   **Do** prioritize high contrast (WCAG AAA) for all financial data points.
*   **Do** use `secondary` (#5f5e5e) for labels to keep the focus on the primary data.

### Don't
*   **Don't** use 1px solid borders to separate sections; it looks "off-the-shelf."
*   **Don't** use pure black (#000000). Use `on_background` (#1b1c1c) for softer, more sophisticated legibility.
*   **Don't** use aggressive "tech" animations. Transitions should be slow and ease-in-out (300ms+) to feel calm and deliberate.
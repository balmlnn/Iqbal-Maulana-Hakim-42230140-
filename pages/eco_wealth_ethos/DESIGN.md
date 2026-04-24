---
name: Eco-Wealth Ethos
colors:
  surface: '#f9f9fc'
  surface-dim: '#dadadc'
  surface-bright: '#f9f9fc'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#f3f3f6'
  surface-container: '#eeeef0'
  surface-container-high: '#e8e8ea'
  surface-container-highest: '#e2e2e5'
  on-surface: '#1a1c1e'
  on-surface-variant: '#42493e'
  inverse-surface: '#2f3133'
  inverse-on-surface: '#f0f0f3'
  outline: '#72796e'
  outline-variant: '#c2c9bb'
  surface-tint: '#3b6934'
  primary: '#154212'
  on-primary: '#ffffff'
  primary-container: '#2d5a27'
  on-primary-container: '#9dd090'
  inverse-primary: '#a1d494'
  secondary: '#006e1c'
  on-secondary: '#ffffff'
  secondary-container: '#91f78e'
  on-secondary-container: '#00731e'
  tertiary: '#790003'
  on-tertiary: '#ffffff'
  tertiary-container: '#a50007'
  on-tertiary-container: '#ffaea3'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#bcf0ae'
  primary-fixed-dim: '#a1d494'
  on-primary-fixed: '#002201'
  on-primary-fixed-variant: '#23501e'
  secondary-fixed: '#94f990'
  secondary-fixed-dim: '#78dc77'
  on-secondary-fixed: '#002204'
  on-secondary-fixed-variant: '#005313'
  tertiary-fixed: '#ffdad5'
  tertiary-fixed-dim: '#ffb4a9'
  on-tertiary-fixed: '#410001'
  on-tertiary-fixed-variant: '#930005'
  background: '#f9f9fc'
  on-background: '#1a1c1e'
  surface-variant: '#e2e2e5'
typography:
  display-lg:
    fontFamily: Manrope
    fontSize: 32px
    fontWeight: '700'
    lineHeight: 40px
    letterSpacing: -0.02em
  headline-md:
    fontFamily: Manrope
    fontSize: 24px
    fontWeight: '600'
    lineHeight: 32px
    letterSpacing: -0.01em
  title-sm:
    fontFamily: Manrope
    fontSize: 18px
    fontWeight: '600'
    lineHeight: 24px
  body-md:
    fontFamily: Manrope
    fontSize: 16px
    fontWeight: '400'
    lineHeight: 24px
  body-sm:
    fontFamily: Manrope
    fontSize: 14px
    fontWeight: '400'
    lineHeight: 20px
  label-caps:
    fontFamily: Manrope
    fontSize: 12px
    fontWeight: '700'
    lineHeight: 16px
    letterSpacing: 0.05em
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  unit: 4px
  xs: 4px
  sm: 8px
  md: 16px
  lg: 24px
  xl: 32px
  container-padding: 20px
  stack-gap: 12px
---

## Brand & Style

The design system is anchored in the concept of "Conscious Prosperity." It bridges the gap between environmental responsibility and financial growth, targeting users who view waste management as a value-generating asset. The UI must evoke a sense of calm, premium reliability, and high-efficiency fintech performance.

The visual style is **Corporate Modern with a Minimalist lean**. It prioritizes extreme clarity and generous white space to reduce cognitive load, ensuring that complex financial data feels accessible. By using deep, organic greens and tactile rounded containers, the interface communicates both ecological roots and banking-grade security. Every interaction should feel intentional, smooth, and high-end.

## Colors

The palette is led by **Premium Green**, a deep forest hue that represents stability and established value. This is supported by **Success Green** for growth-oriented actions and positive financial trends. 

**Neutral Tones:**
- **Primary Text:** #1A1C1E (Off-black for better readability).
- **Secondary Text:** #5E6368 (For labels and hints).
- **Surface:** #F8F9F8 (A very subtle green-tinted white for secondary card backgrounds).

The "Clean White" background is the primary canvas, ensuring the "Premium Green" components stand out with authority. Avoid pure black; use the deep neutral for all dark elements to maintain a softer, more organic feel.

## Typography

**Manrope** is selected for its geometric yet warm characteristics. It strikes the perfect balance between the technical requirements of a fintech app and the friendly, approachable nature of an eco-conscious platform.

- **Headlines:** Use tight letter-spacing and semi-bold weights to convey strength.
- **Data Points:** Currency and weight measurements should use the `title-sm` or `headline-md` tokens for prominence.
- **Labels:** Use `label-caps` for overlines and category tags to create a clear information hierarchy.

## Layout & Spacing

This design system utilizes a **fluid grid** optimized for mobile viewports, with a standard 4-column structure for interior card content. 

- **Safe Zones:** A 20px horizontal margin is maintained across all screens to ensure content doesn't feel cramped against the bezel.
- **Rhythm:** Spacing follows a 4px baseline grid. Use 16px (`md`) for internal card padding and 24px (`lg`) for vertical section separation. 
- **Efficiency:** Group related financial items (like transaction lists) with 12px gaps to maintain a tight, efficient data density.

## Elevation & Depth

Depth in the design system is achieved through **Ambient Shadows** and **Tonal Layering**. 

- **Shadow Profile:** Shadows are extremely soft, using the Primary Green color slightly tinted into the shadow (e.g., `rgba(45, 90, 39, 0.08)`). Blur radii should be high (12px to 20px) with low vertical offsets (4px) to make cards appear as if they are floating just above the surface.
- **Stacking:** Primary surfaces are white. Secondary surfaces (like the background of a list) use the light off-white (#F8F9F8) to create a subtle recessed look without needing heavy borders.

## Shapes

The shape language is defined by **High-Radius Geometry**. 

- **Standard Cards:** Minimum 16px corner radius. This softens the "financial" aspect and makes the "eco" aspect feel more organic.
- **Main Action Buttons:** 12px radius to differentiate from the larger card shapes while maintaining a consistent visual family.
- **Data Chips:** Full pill-shaped (rounded-full) for status indicators and category tags.

## Components

**Buttons:**
- **Primary:** Solid #2D5A27 with white text. High-height (56px) for easy thumb tapping.
- **Secondary:** Outlined with #2D5A27 or light green ghost backgrounds.

**Cards:**
- Main dashboard cards must use the 16px radius and the ambient shadow. Include a subtle 1px inner stroke in a lighter green to add a "glass" or "premium" edge detail.

**Input Fields:**
- Large, clear labels with #F8F9F8 background fills when inactive, switching to a white background with a 2px Primary Green border when focused.

**Iconography:**
- Use "Duotone" or "Thin-line" icons with rounded terminals. Avoid sharp corners in icons to match the UI's roundedness.

**Specialized Components:**
- **Impact Tracker:** A custom progress bar component using a gradient from #2D5A27 to #4CAF50 to visualize environmental contributions.
- **Wallet Summary:** A high-contrast card using the Primary Green as the background with white typography for the most important balance information.
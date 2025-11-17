# VC Explorer Programme - Exits Module Presentation

This is an interactive HTML presentation for teaching venture capital exits and fund returns.

## Slide Numbering Convention

**IMPORTANT**: When referencing slides in this project, always use the slide number shown in the **lower-left counter** of the presentation (e.g., "1 / 8").

The first slide (Welcome) is **slide 1**, not slide 0.

### Current Slide Structure

| Counter # | Code ID | Slide Title |
|-----------|---------|-------------|
| 1 | slide-0 | Welcome - VC Explorer Programme |
| 2 | slide-1 | A Typical VC Fund Portfolio |
| 3 | slide-2 | What drives returns for a VC? |
| 4 | slide-3 | What drives returns for a VC? (Diagram) |
| 5 | slide-4 | To summarize: four levers determine VC returns |
| 6 | slide-5 | To summarize: four levers (Entry Price highlighted) |
| 7 | slide-6 | To summarize: four levers (Exit Price highlighted) |
| 8 | slide-7 | When We Invest... (Unicorns) |
| 9 | slide-8 | Reality is a bit less wonderful |
| 10 | slide-9 | What are their paths? (Card flipping) |
| 11 | slide-10 | We operate with 5 potential exit outcomes |
| 12 | slide-11 | Examples of exit outcomes and their exit multiples |
| 13 | slide-12 | Power-Law Distribution of Startup Returns |
| 14 | slide-13 | How Do VCs Actually Exit? |
| 15 | slide-14 | IPO (Initial Public Offering) only |
| 16 | slide-15 | Examples of startups that have done IPO |
| 17 | slide-16 | IPO + Trade sale (acquisition) |
| 18 | slide-17 | Examples of startups that have done trade sales |
| 19 | slide-18 | IPO + Trade sale + Secondary sale |
| 20 | slide-19 | Examples of startups with secondary sales |
| 21 | slide-20 | All four exit types (IPO, Trade sale, Secondary, Write-off) |
| 22 | slide-21 | To summarize: four levers (Time to Exit highlighted) |
| 23 | slide-22 | Understanding Time to Exit |
| 24 | slide-23 | To summarize: four levers (Ownership at Exit highlighted) |
| 25 | slide-24 | Round-by-Round Cap Table (Hero Fund) |
| 26 | slide-25 | Round-by-Round Cap Table - Realistic Scenario |
| 27 | slide-26 | A Simple Venture Fund Cash Flow Example |
| 28 | slide-27 | What Is IRR? |
| 29 | slide-28 | The Hurdle Rate |
| 30 | slide-29 | How Carry Works When the Hurdle Is Exceeded |
| 31 | slide-30 | Two Scenarios: Below vs. Above Hurdle |
| 32 | slide-31 | Cash Flow with GP Carry Breakdown |
| 33 | slide-32 | Time to apply what you've learned |
| 34 | slide-33 | Exercise - Background |
| 35 | slide-34 | Exercise 1 & 2 - Tasks |
| 36 | slide-35 | Exercise Resources (link to Excel) |

## Color Palette

- Background: `#9DBEBC` (teal)
- Accent: `#FF6B35` (orange)
- Text: White and `#333`

## Key Animations

- **Slide 2**: 50 companies appear one by one (63ms delay), then time axis appears below showing Years 1-3
- **Slide 3**: Returns diagram reveals in 5 steps on click/spacebar:
  1. Entry Price box (€5M)
  2. Exit Price box (€200M)
  3. Time arrow connecting them with gradient - "Time to Exit" label is large (32px, same size as price values)
  4. Entry ownership pie chart (10% red slice)
  5. Exit ownership pie chart (7% red slice, showing dilution) with bracket and "→ ownership at exit" annotation on the right
  - Each step requires a click/spacebar press
  - Layout: [Entry Price + pie below] | Time Arrow | [Exit Price + pie below + bracket annotation]
  - Gap between boxes: 100px
  - Arrow is positioned to align with middle of price boxes
  - Exit ownership includes visual emphasis: right-side bracket + arrow + "ownership at exit" text (26px)
- **Slide 4**: Factor explanation cards (static, no animation)
  - 2x2 grid layout with 4 cards
  - Entry Price, Exit Price (Value), Time to Exit, Ownership at Exit
  - Each card has title and 2-3 bullet points explaining the factor
- **Slide 5**: Duplicate of Slide 4 with Entry Price card highlighted (static, no animation)
  - Entry Price card has dashed orange border (3px solid + 2px dashed outer ring)
  - Card is slightly scaled up (1.05x) with enhanced shadow
  - Purpose: Shows focus is now on Entry Price / valuation
- **Slide 6**: 50 unicorns appear instantly (no animation)
- **Slide 7**: Clean text only
- **Slide 8**: 50 cards instant, then random card flips every 2 seconds with "?" mark (continuous until navigation)
- **Slide 9**: 5 outcome cards appear one by one on each click/spacebar press. Headline stays in fixed position.
- **Slide 15**: IPO card only (static, no animation)
- **Slide 16**: IPO examples - 3 example cards with company name, details (static)
- **Slide 17**: IPO + Trade sale cards - IPO dimmed with overlay, Trade sale active (static)
- **Slide 18**: Trade sale examples - 3 example cards (WhatsApp, Instagram, YouTube) (static)
- **Slide 19**: IPO + Trade sale + Secondary sale - first two dimmed, Secondary active (static)
- **Slide 20**: Secondary sale examples - 3 example cards (SpaceX, Stripe, Klarna) (static)
- **Slide 21**: All four exit types - first three dimmed, Write-off/liquidation active (static)
  - Progressive reveal of exit types with dimming of previously shown cards
  - Dimming overlay: rgba(157, 190, 188, 0.3) - subtle teal overlay on inactive cards
  - Each card displays: Exit Type (with icon), Buyer type, Liquidity, Typical outcome, Notes
  - Clean card layout with rounded borders and light shadows
  - Icon placeholders (orange circles) left of each exit type title
- **Slide 25**: Round-by-Round Cap Table showing Hero Fund ownership through 8 rounds (progressive reveal)
  - 2x4 grid layout: 4 boxes in first row, 4 boxes in second row (Founding → Pre-seed → Seed → Series A | Series B → Series C → Series D → IPO)
  - Each box reveals on click/spacebar press
  - Data displayed per round:
    - Pre-money, New money, Post-money valuations (separate lines, e.g., "Pre-money: €2M")
    - Hero Fund info in bordered box: Hero invested (if >0), Hero Fund %, Hero Fund value
  - Hero Fund numbers highlighted in blue (#4A90E2) with pulse animation on reveal
  - Hero Fund investment amounts highlighted in orange (#FF6B35)
  - IPO box (final round) has green accent (#50C878) instead of orange
  - Timeline arrows connect boxes in each row (gradient from orange to light orange)
  - Numbers formatted intelligently: decimals only shown when non-zero (€1M vs €0.3M)
  - Currency: €XM format
  - Demonstrates dilution (13.0% → 6.4%) and value compounding (€0.3M → €64M)
  - Total invested: €0.9M (€0.3M pre-seed + €0.6M seed)
  - Final exit: €1,000M (€1B) IPO
- **Slide 26**: Round-by-Round Cap Table - Realistic Scenario (all boxes displayed at once, no animation)
  - Same 2x4 grid layout but with bridge rounds included
  - 8 rounds: Founding → Pre-seed → Bridge → Seed | Series A → Bridge → Series B → Trade Sale
  - All 8 cards are visible immediately upon entering the slide (no progressive reveal like slide 25)
  - Shows more realistic scenario with:
    - Bridge rounds after Pre-seed and Series A where Hero doesn't participate (dilution)
    - Hero only invests in Pre-seed (€0.3M) and Seed (€0.6M)
    - Modest exit via trade sale at €150M (not IPO)
  - Demonstrates impact of dilution from non-participating rounds
  - Trade Sale box (final round) has green accent like IPO
  - Total invested: €0.9M
  - Final ownership: 9.8%
  - Exit value: €14.7M (16.3x return vs 71x in optimistic scenario)

## Animation Persistence

**IMPORTANT**: All animations persist when navigating forward and backward through slides.

- Once an animation has played, it remains in its completed state when returning to that slide
- Slide 2: Companies and time axis stay visible
- Slide 4: Returns diagram stays in completed state when returning
- Slide 5-7, 14-21: Static content, no animations
- Slide 8: Unicorns stay visible
- Slide 10: Card flipping stops when leaving, but cards remain visible when returning
- Slide 11: Once outcome cards are revealed, they stay revealed when returning to the slide
- Slide 12: Multiples columns stay revealed when returning
- Slide 13: Power law bars stay revealed when returning
- Slide 23: Time bullets and IRR chart stay revealed when returning
- Slide 25: Once round boxes are revealed, they stay revealed when returning to the slide
- Slide 26: All boxes displayed immediately (no animation)
- Slides 27-36: Static content, no animations (fund economics education slides and exercise slides)
- **Do NOT reset animations** when re-entering slides - users should be able to navigate freely without losing progress

## Fund Economics Module (Slides 27-36)

These slides teach LP cash flows, IRR, hurdle rates, carried interest, and include exercise slides:

- **Slide 27**: LP cash flow table showing 10-year fund lifecycle with PIC, distributions, and net cash flows. Includes summary statistics (€50M total PIC, €88M distributions, 11.8% IRR)
- **Slide 28**: IRR definition and visualization showing the net cash flow timeline from previous slide with Excel formula and calculation result (11.8% IRR)
- **Slide 29**: Hurdle rate concept with bar chart visualization comparing achieved IRR (11.8%) vs. hurdle (8%), plus annotations about carry activation
- **Slide 30**: Waterfall diagram showing how carry works when hurdle is exceeded - from PIC (€50M) to total returns (€88M) to preferred return (€81M) to carry pool (€7M) split 80/20 between LPs/GPs
- **Slide 31**: Side-by-side comparison of two scenarios (Case A: 7.2% IRR, no carry vs. Case B: 11.8% IRR, €1.4M GP carry)
- **Slide 32**: Cash flow table with GP carry breakdown - shows same cash flows as slide 27 but splits the €88M total distributions into €86.6M to LPs and €1.4M GP carry, with explanation of the 80/20 split of the €7M carry pool
- **Slide 33**: Transition slide - "Time to apply what you've learned"
- **Slide 34**: Exercise background - €50M fund scenario with DeepDive ApS portfolio company
- **Slide 35**: Exercise 1 (Fund IRR calculation) and Exercise 2 (Secondary exit opportunity with tasks)
- **Slide 36**: Exercise resources with link to Excel sheet (https://bit.ly/vcexplorer)

## Technical Notes

- Navigation: Arrow keys (left/right), spacebar (forward), or click anywhere (forward)
- Built with vanilla HTML/CSS/JavaScript
- All animations use CSS transitions and JavaScript timing
- Single file: `presentation.html`
- Total slides: 36
- Slide counter in lower-left corner shows progress (e.g., "1 / 36")

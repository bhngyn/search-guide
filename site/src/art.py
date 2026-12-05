"""Original inline SVG chapter emblems (48x48, stroke only; .ac = red accent)."""
def _svg(inner):
    return '<svg viewBox="0 0 48 48" class="em" focusable="false" aria-hidden="true">%s</svg>' % inner

EMBLEMS = {
    "verification": _svg('<path d="M11 6.500h17.500l8 8.200V41H11z"/><path d="M28.500 6.500v8.500h8"/><path d="M16 21h14M16 26.500h8"/><circle class="ac pf" cx="31.500" cy="34" r="7.500"/><path class="ac" d="M27.800 34.200l2.700 2.800 4.800-5.600"/>'),
    "images": _svg('<rect x="6" y="9" width="36" height="30" rx="1.500"/><path d="M6.500 33.500l9.500-10.500 7 7.500 5-4.500 13.500 12"/><circle class="ac" cx="30" cy="19.500" r="5.500"/><path class="ac" d="M30 10.500v5M30 23.500v5M21 19.500h5M34 19.500h5"/>'),
    "geolocation": _svg('<path d="M5 13l12-4 14 5 12-4v26l-12 4-14-5-12 4z"/><path d="M17 9v26M31 14v26"/><path class="ac pf" d="M24 32s-7-7.600-7-13a7 7 0 0114 0c0 5.400-7 13-7 13z"/><circle class="ac" cx="24" cy="19" r="2.200"/>'),
    "archives": _svg('<rect x="8" y="6" width="32" height="37" rx="1.500"/><path d="M8 24.500h32"/><rect class="ac" x="18" y="11" width="12" height="5.500"/><path d="M20.500 20h7"/><rect x="18" y="29" width="12" height="5.500"/><path d="M20.500 38h7"/>'),
    "collecting": _svg('<path d="M7 27v13h34V27"/><path d="M7 27h10l3 5h8l3-5h10"/><path class="ac" d="M24 6v17M17 16l7 7 7-7"/>'),
    "people": _svg('<rect x="5" y="10" width="38" height="28" rx="2"/><circle cx="16" cy="21" r="4"/><path d="M9.500 33c.800-4.500 3.300-6.500 6.500-6.500s5.700 2 6.500 6.500"/><path d="M27 19h11M27 24.500h11"/><path class="ac" d="M27 31h6"/><circle class="ac" cx="37" cy="31" r="1.300"/>'),
    "query": _svg('<rect x="4" y="15" width="40" height="18" rx="9"/><path class="ac" d="M11.500 21v4.500M14.500 21v4.500M26.500 21v4.500M29.500 21v4.500"/><path d="M18.500 27.500h4.500"/><circle cx="36" cy="23.500" r="2.800"/><path d="M38.100 25.700l2.400 2.500"/>'),
    "ai": _svg('<path d="M7 9h34v22H22l-8 7v-7H7z"/><path d="M19 14l1.800 4.700 4.700 1.800-4.700 1.800L19 27l-1.800-4.700-4.700-1.800 4.700-1.800z"/><path class="ac" d="M28.500 20.500l3 3 5.500-6.500"/>'),
    "sensemaking": _svg('<path class="ac" d="M12.800 12.600l21.300 2M35 17.600L16 35M17 36.700l15-1.400"/><circle class="pf" cx="10" cy="12" r="3"/><circle class="pf" cx="37" cy="15" r="3"/><circle class="pf" cx="14" cy="37" r="3"/><circle class="pf" cx="35" cy="35" r="3"/>'),
    "safety": _svg('<path d="M24 5l15 5.500v11c0 9.500-6.300 17-15 21-8.700-4-15-11.500-15-21v-11z"/><path class="ac" d="M16.500 24l5 5 10-11"/>'),
}

from data.components import COMPONENTS_BY_ID, CATEGORIES


def analyze_build(build: dict[str, str]) -> dict:
    """Analyze compatibility, total price, wattage, missing parts, bottleneck & FPS."""
    total_usd = 0.0
    total_tdp = 0
    parts = {}

    for cat, comp_id in build.items():
        comp = COMPONENTS_BY_ID.get(comp_id)
        if comp:
            parts[cat] = comp
            total_usd += comp["price_usd"]
            total_tdp += comp.get("tdp", 0)

    issues = []
    cpu = parts.get("cpu")
    mb = parts.get("motherboard")
    ram = parts.get("ram")
    gpu = parts.get("gpu")
    psu = parts.get("psu")
    case = parts.get("case")

    # 1. CPU <-> Motherboard socket
    if cpu and mb:
        if cpu.get("socket") != mb.get("socket"):
            issues.append(
                f"• CPU socket ({cpu.get('socket')}) ≠ Motherboard ({mb.get('socket')})"
            )

    # 2. Motherboard <-> RAM type
    if mb and ram:
        if mb.get("ram_type") != ram.get("ram_type"):
            issues.append(
                f"• Motherboard RAM ({mb.get('ram_type')}) ≠ RAM ({ram.get('ram_type')})"
            )

    # 3. PSU wattage vs Total TDP + 120W headroom
    recommended_psu = total_tdp + 120 if total_tdp > 0 else 0
    if psu and total_tdp > 0:
        psu_w = psu.get("wattage", 0)
        if psu_w < total_tdp + 80:
            issues.append(
                f"• PSU ({psu_w}W) too weak for system ({total_tdp}W, rec. {recommended_psu}W+)"
            )

    # 4. Case <-> Motherboard form factor
    if case and mb:
        case_ff = case.get("form_factor", "ATX")
        mb_ff = mb.get("form_factor", "ATX")
        if case_ff == "mATX" and mb_ff == "ATX":
            issues.append("• Case (mATX) cannot fit ATX Motherboard")

    missing = [
        c["id"].upper()
        for c in CATEGORIES
        if c["required"] and c["id"] not in parts
    ]

    # Bottleneck & FPS calculation
    fps_data = None
    if cpu and gpu:
        cpu_s = cpu.get("score", 50)
        gpu_s = gpu.get("score", 50)
        diff = abs(cpu_s - gpu_s)
        bottleneck_pct = min(45, round(diff * 0.45, 1))
        if cpu_s < gpu_s - 10:
            bottleneck_side = "CPU"
        elif gpu_s < cpu_s - 10:
            bottleneck_side = "GPU"
        else:
            bottleneck_side = "Balanced"

        combined = (gpu_s * 0.72 + cpu_s * 0.28)
        fps_data = {
            "bottleneck_pct": bottleneck_pct,
            "bottleneck_side": bottleneck_side,
            "cs2_1080p": int(combined * 4.2),
            "valorant_1080p": int(combined * 4.8),
            "gtav_1080p": int(combined * 1.65),
            "cyberpunk_1440p": int(combined * 0.95),
        }

    return {
        "total_usd": total_usd,
        "total_tdp": total_tdp,
        "recommended_psu": recommended_psu,
        "issues": issues,
        "missing": missing,
        "is_compatible": len(issues) == 0,
        "is_complete": len(missing) == 0,
        "fps": fps_data,
        "parts": parts,
    }

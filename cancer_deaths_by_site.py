"""Cancer deaths in Ireland by site, 2007 vs 2018 (CSO PxStat VSD13; VSD12 for the standardised rate).
Independent learning exercise on public data. Run: python cancer_deaths_by_site.py (pandas, matplotlib, theme.py)."""
import os, urllib.request, pandas as pd, theme as T
API = "https://ws.cso.ie/public/api.restful/PxStat.Data.Cube_API.ReadDataset/%s/CSV/1.0/en"
for t in ("VSD13", "VSD12"):
    if not os.path.exists(t + ".csv"): urllib.request.urlretrieve(API % t, t + ".csv")
d = pd.read_csv("VSD13.csv", encoding="utf-8-sig"); d = d[(d["Statistic Label"].str.contains("Number")) & (d.Sex == "Both sexes")]
b = d.pivot_table(index="ICD 10 Diagnostic Group", columns="Year", values="VALUE")
tot = b.loc["C00-C97 Total Malignant neoplasm"]
sites = b.drop(["C00-C97 Total Malignant neoplasm", "C00-D48 Neoplasms"])
# Check: site rows add up to the malignant total in every year (2007: C97 'multiple sites' only exists in 2007, kept as 'Other')
assert (sites.fillna(0).sum() - tot).abs().max() == 0
short = {"C15-C26 Digestive organs": "Digestive organs", "C30-C39 Respiratory and intrathoracic organs": "Lung and chest", "C50 Breast": "Breast",
         "C60-C63 Male genital organs": "Male genital", "C51-C58 Female genital organs": "Female genital", "C81-C96 Lymphoid, haematopoietic and related tissue": "Blood and lymph",
         "C64-C68 Urinary tract": "Urinary tract", "C76-C80 Ill-defined, secondary, and unspecified sites": "Ill-defined / unspecified",
         "C69-C72 Eye, brain and other parts of central nervous system": "Brain and eye"}
s = sites.fillna(0).copy(); s["name"] = [short.get(i, "Other") for i in s.index]; g = s.groupby("name")[[2007, 2018]].sum()
g["sh07"] = 100 * g[2007] / tot[2007]; g["sh18"] = 100 * g[2018] / tot[2018]; g["chg"] = 100 * (g[2018] / g[2007] - 1)
g = g.sort_values("sh18"); g.round(1).to_csv("cancer_deaths_by_site.csv"); print(g.round(1).to_string())
r = pd.read_csv("VSD12.csv", encoding="utf-8-sig"); r = r[(r["Area of Residence"] == "State") & (r["Cause of Death"] == "Neoplasms")].set_index("Year").VALUE
print(f"cancer deaths {int(tot[2007]):,} to {int(tot[2018]):,} ({100*(tot[2018]/tot[2007]-1):+.1f}%); standardised neoplasm rate 2007 {r[2007]} 2018 {r[2018]} ({100*(r[2018]/r[2007]-1):+.1f}%)")
g = g.drop("Ill-defined / unspecified").drop("Other").sort_values("chg"); k = len(g)
tchg = 100 * (tot[2018] / tot[2007] - 1)
f = T.fig(); T.header(f, "Project 16  |  CSO cancer deaths by site, 2007 to 2018", "Lung cancer deaths rose least of the big sites")
ax = f.add_axes([.20, .14, .42, .62])
ax.barh(range(k), g.chg, color=[T.HI if n == "Lung and chest" else T.ACC for n in g.index], height=.62)
for i, (n, v) in enumerate(g.chg.items()): ax.text(v + .8, i, f"+{v:.0f}%  ({int(g.loc[n, 2007]):,} to {int(g.loc[n, 2018]):,})", color=T.TXT, fontsize=11, fontweight="bold", va="center", bbox=dict(facecolor=T.NAVY if hasattr(T, "NAVY") else "#0B1F3A", edgecolor="none", pad=1.5))
ax.axvline(tchg, color=T.MUTED, lw=1.5, ls="--"); ax.text(tchg + .5, -.9, f"all cancers +{tchg:.0f}%", color=T.MUTED, fontsize=11)
ax.set_yticks(range(k)); ax.set_yticklabels(g.index, fontsize=12); ax.set_xlim(0, 75); ax.set_xticks([]); ax.grid(False); ax.set_ylim(-1.2, k - .4)
ax.set_title("Change in deaths per year, 2007 to 2018", color=T.TXT, fontsize=14, loc="left", pad=8)
T.big(f, .68, .80, f"+{tchg:.0f}%", f"cancer deaths, {int(tot[2007]):,} to {int(tot[2018]):,}", T.HI, w=26)
T.big(f, .68, .46, f"+{100*(r[2018]/r[2007]-1):.0f}%", f"age-standardised cancer death\nrate, {r[2007]:.2f} to {r[2018]:.2f} per 1,000", T.ACC, w=26)
T.footer(f, "Source: CSO tables VSD13, VSD12. Both sexes. Site rows add up to the total in every year.")
f.savefig("cancer_deaths_by_site_chart.png", dpi=150); f.savefig("/downloads/theme/p16_post.png")

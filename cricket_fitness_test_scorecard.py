"""Cricket fitness scorecard."""
def yoyo_distance(level):
    # approx cumulative distance for Yo-Yo IR1 level (e.g. 16.1)
    whole=int(level); frac=round((level-whole)*10)
    base={10:320,12:720,14:1280,16:2000,18:2800,20:3800}
    keys=sorted(base); low=max(k for k in keys if k<=whole)
    return base[low]+(whole-low)*360+frac*40
def grade(value,thresholds):
    for score,limit in thresholds:
        if value<=limit: return score
    return 40
def scorecard(role,yoyo,sprint20,agility,pushups):
    scores={}
    scores["Yo-yo endurance"]=min(100,yoyo_distance(yoyo)/28)
    scores["20m sprint"]=grade(sprint20,[(100,2.9),(85,3.1),(70,3.3),(55,3.6)])
    scores["Agility (505)"]=grade(agility,[(100,2.2),(85,2.4),(70,2.6),(55,2.9)])
    scores["Push-ups"]=min(100,pushups*2)
    weights={"Batter":(0.25,0.3,0.25,0.2),"Bowler":(0.4,0.2,0.15,0.25),"All-rounder":(0.3,0.25,0.2,0.25)}
    w=weights.get(role,weights["All-rounder"])
    total=sum(s*wt for s,wt in zip(scores.values(),w))
    return scores,total
def main():
    scores,total=scorecard("All-rounder",yoyo=16.5,sprint20=3.05,agility=2.35,pushups=42)
    print(f"Yo-yo 16.5 ~ {yoyo_distance(16.5)} m")
    for k,v in scores.items(): print(f"  {k:<18} {v:.0f}/100")
    label="Match ready" if total>=80 else "Nearly there" if total>=65 else "Build base first"
    print(f"Overall readiness: {total:.1f}% - {label}")
if __name__=="__main__": main()

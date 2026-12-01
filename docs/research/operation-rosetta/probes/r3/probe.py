import json,sys,yaml
from jsonschema import Draft202012Validator as V
S=sys.argv[1]
mt=json.load(open(f"{S}/spec-kitty-charter/contracts/packs/schemas/mission-type.schema.json"))
lc=json.load(open(f"{S}/spec-kitty-charter/contracts/packs/schemas/lifecycle.schema.json"))
base={"schema_version":"1.0","id":"x","title":"X","description":"d","steps":[{"id":"a","title":"A"},{"id":"b","title":"B"}]}
def t(name,schema,doc):
    errs=[e.message[:110] for e in V(schema).iter_errors(doc)]
    print(f"{name}: {'ACCEPTED' if not errs else 'REFUSED: '+errs[0]}")
import copy
t("mission-type baseline",mt,base)
for k,v in [("transitions",[{"to":"a","event":"changes_requested"}]),("guard",[{"ref":"g"}]),("on_enter",{"emit":["x.y"]}),("submachine",{"lifecycle":"work-package","per":"work_package"}),("role","reviewer"),("agent_profile","reviewer-renata"),("depends_on",["a"]),("raci",{}),("mission_type","child"),("delegates_to",{"kind":"mission_type","candidates":["plan"]})]:
    d=copy.deepcopy(base); d["steps"][1][k]=v; t(f"step.{k}",mt,d)
d=copy.deepcopy(base); d["steps"][1]["substeps"]=[{"id":"s","description":"d","delegates_to":{"kind":"mission_type","candidates":["plan"]}}]; t("substep delegates_to kind=mission_type",mt,d)
d=copy.deepcopy(base); d["steps"][1]["substeps"]=[{"id":"s","description":"d","substeps":[{"id":"q","description":"d"}]}]; t("nested substeps",mt,d)
d=copy.deepcopy(base); d["steps"][1]["expected_output_artifacts"]=[{"artifact_key":"evidence.review","artifact_class":"evidence","path_pattern":"review.md","blocking":True}]; t("evidence output, blocking",mt,d)
d=copy.deepcopy(base); d["states"]=[{"id":"s"}]; t("type-level states",mt,d)
L={"schema_version":"1.0","id":"light","title":"Light","initial":"todo","states":[{"id":"todo","title":"T"},{"id":"shipped","title":"S","terminal":True}],"transitions":[{"from":"todo","to":"shipped","event":"ship","guard":[{"ref":"review-ref","blocking":False}]}]}
t("custom 2-state lifecycle",lc,L)
l2=copy.deepcopy(L); l2["states"][0]["on_enter"]={"emit":["a.b"]}; t("lifecycle state.on_enter",lc,l2)
l2=copy.deepcopy(L); l2["transitions"][0]["on_transition"]={"emit":["a.b"]}; t("lifecycle transition.on_transition",lc,l2)
l2=copy.deepcopy(L); l2["transitions"][0]["role"]="reviewer"; t("lifecycle transition.role",lc,l2)
real=yaml.safe_load(open(f"{S}/spec-kitty-open-packs/packs/foundation/lifecycles/work-package.lifecycle.yaml")); t("open-packs work-package lifecycle",lc,real)

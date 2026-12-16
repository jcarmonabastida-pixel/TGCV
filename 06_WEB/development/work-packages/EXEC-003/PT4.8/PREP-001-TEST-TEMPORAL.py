"""Read-only historical engine check. Run from repository root with Python 3."""
import subprocess, tempfile, pathlib, importlib.util, sys, json, copy
ENGINE="d717c36831c7a203ec7cdc15c79bc23351f36e63:prototypes/collective_toy/collective_toy_engine_001.py"
FIXTURE="53e8e6adc6172dc70573c81d82649d169f310f37:06_WEB/development/work-packages/EXEC-003/PT4.8/PREP-001-FIXTURE-TEMPORAL.json"
def read(ref):
    return subprocess.check_output(["git","show",ref])
def main():
    model=json.loads(read(FIXTURE))
    with tempfile.TemporaryDirectory() as tmp:
        p=pathlib.Path(tmp)/"engine.py"
        p.write_bytes(read(ENGINE))
        spec=importlib.util.spec_from_file_location("historical_engine",p)
        engine=importlib.util.module_from_spec(spec)
        sys.modules[spec.name]=engine
        spec.loader.exec_module(engine)
        cases=[
            ("O01","baseline",["T1","T2"],"PASS","S3",2,None),
            ("O02","baseline",["T3","T4"],"BLOCKED","S2",1,"temporal_prerequisite_not_satisfied"),
            ("O03","baseline",["T1","T5","T3","T4"],"PASS","S3",4,None),
            ("O04","false_T1",["T1"],"BLOCKED","S0",0,"condition_not_true"),
            ("O05","unknown_T1",["T1"],"BLOCKED","S0",0,"condition_not_true"),
            ("O06","disable_T2",["T1","T2"],"BLOCKED","S1",1,"transition_disabled_by_scenario"),
            ("O07","disable_T2",["T1","T5","T3","T4"],"PASS","S3",4,None)]
        for id,scenario,seq,status,state,n,reason in cases:
            r=engine.execute_sequence(model,scenario,seq)
            actual=(r["status"],r["final_state"],len(r["steps"]),(r["blocked_step"] or {}).get("reason"))
            assert actual==(status,state,n,reason),(id,actual)
            if id=="O02":
                assert r["blocked_step"]["required_transition_id"]=="T1"
            print(id,"PASS")
        expected={"baseline":["S0","S1","S2","S3"],"false_T1":["S0","S2"],"unknown_T1":["S0","S2"],"disable_T2":["S0","S1","S2","S3"]}
        for depth in (4,1):
            m=copy.deepcopy(model)
            m["exploration"]["max_depth"]=depth
            results=engine.run_model(m)["scenario_results"]
            for id,states in expected.items():
                assert sorted(results[id]["reachable_states"])==states,(depth,id,results[id])
            if depth==1:
                assert results["baseline"]["truncated"]
            print("REACH",depth,"PASS")
        print("PASS: historical engine checks; not integrated acceptance")
if __name__=="__main__":
    main()

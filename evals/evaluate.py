def evaluate(r): return {"passed":r.get("flight_control") is False and len(r.get("results",[]))==6}

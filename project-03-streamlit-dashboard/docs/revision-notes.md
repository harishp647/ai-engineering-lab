# Revision notes

## Quick recap
Project 1: communicate via REST. Project 2: collect hardware metrics. Project 3: display metrics graphically using Streamlit. Alienware runs the UI; Jetson runs the API.

## Dry run
Open localhost:8501 → Streamlit executes dashboard.py → requests.get calls Jetson → JSON becomes dict → metric cards display values → timestamped sample appended → pandas table → line charts → timed fragment rerun.

## Java comparisons
dict = Map; list of dicts = List<Map>; requests = REST client; try/except = try/catch; f-string = formatted string; session state = per-session state; pandas DataFrame = tabular data abstraction.

## Interview questions
1. Why separate frontend and backend? Independent UI and hardware responsibilities.
2. Why run Streamlit on Alienware? Preserve Jetson shared memory for inference.
3. Why session state? Retain samples across Streamlit reruns.
4. Why cap history? Bound memory growth.
5. Why use None for missing metrics? Avoid misleading zero readings.
6. Why timeout? Prevent indefinite network waits.
7. Why separate temperature and utilization charts? Different measurement units.
8. Why use fragment? Refresh a portion of the UI independently.

## Verification checklist
- [ ] Install dependencies on Alienware
- [ ] Verify Project 2 API
- [ ] Open dashboard
- [ ] Verify metrics and multiple chart samples
- [ ] Test manual and automatic refresh
- [ ] Test unavailable API and recovery
- [ ] Verify clear history and IP change

No hardware/browser testing has been performed for Project 3 yet.

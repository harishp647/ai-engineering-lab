# Beginner-friendly code explanation

## Imports
os reads environment variables; datetime timestamps readings; requests calls REST APIs; pandas organizes rows into a table; streamlit creates the UI. Think of Streamlit as a Python UI framework rather than a separate React frontend.

## Sidebar and configuration
st.set_page_config sets page title and layout. st.sidebar.text_input returns the entered IP string. slider returns an integer; checkbox returns a boolean. The f-string inserts the IP into the API URL (like Java string formatting).

## REST client
fetch_metrics uses requests.get with a 15-second timeout. raise_for_status raises on HTTP errors. json() converts JSON into Python objects. The function validates the basic response shape. This resembles a Spring REST client. The Jetson still collects all hardware metrics.

## Display
metric_value formats a number to two decimal places; None means unavailable. fields is a list of tuples containing label, dictionary key and unit. zip pairs each Streamlit column with a metric definition. col.metric renders a card. data.get(key) resembles Java Map.get(key).

## Refresh and state
Streamlit normally reruns scripts after widget interaction. @st.fragment allows the dashboard section to rerun independently on a timer. run_every=None disables timed refresh. The Refresh now button triggers a fragment rerun. st.session_state is per browser session and survives reruns, unlike ordinary local variables. Changing IP resets history.

## Charts
Each successful request appends a dictionary with timestamp and readings to history. history[-120:] keeps the latest 120 samples (Python slicing). pandas.DataFrame converts the list of dictionaries into rows and columns. set_index("time") uses timestamps for the chart x-axis. to_numeric with errors="coerce" preserves missing values as NaN. st.line_chart draws the selected columns. Utilization and temperature use separate charts because units differ.

## Error handling
try/except catches network and response errors, displays a message and skips recording a fake sample. RAM warning at 80% is an illustrative planning threshold, not a hardware safety limit. Available memory and swap activity are more informative for diagnosing pressure.

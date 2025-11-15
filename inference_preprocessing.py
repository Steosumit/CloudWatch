"""
Preprocessing module for inference tasks
"""

import pandas as pd
import numpy as np
from io import StringIO
from sklearn.preprocessing import LabelEncoder

# Sample code for testing
text = """bytes_in,bytes_out,creation_time,end_time,src_ip,src_ip_country_code,protocol,response.code,dst_port,dst_ip,rule_names,observation_name,source.meta,source.name,time,detection_types
5102450,1530,2024-11-14T10:30:00Z,2024-11-14T10:30:05Z,185.120.100.5,RU,HTTPS,403,443,10.138.69.97,SQL Injection Attempt,Suspicious Payload Detection,AWS_WAF_Log,prod_api_gateway,2024-11-14T10:30:00Z,"waf_rule, anomaly_detection"
1024,9876540,2025-11-14T15:00:00Z,2025-11-14T15:00:15Z,192.168.1.10,US,HTTPS,200,443,10.0.1.5,High Outbound Traffic Alert,Data Exfiltration Pattern,internal_flow_log,database_server_01,2025-11-14T15:00:00Z,"volume_analysis, anomaly_detection"
550,120,2025-11-14T15:01:00Z,2025-11-14T15:01:01Z,203.0.113.45,CN,TCP,403,8080,10.0.1.5,Suspicious Port Activity,Adversary Reconnaissance,firewall_log,proxy_server_03,2025-11-14T15:01:00Z,"signature_match, policy_violation"
256,4590,2025-11-14T15:02:00Z,2025-11-14T15:02:00Z,73.12.34.56,CA,HTTPS,200,443,10.0.1.5,N/A,Normal Web Interaction,application_log,load_balancer_01,2025-11-14T15:02:00Z,N/A"""

# Create a function to preprocess the text data and make a df with the columns : ['creation_time', 'end_time', 'traffic_intensity_log', 'bytes_in_log','src_ip_encoded', 'src_ip_country_code_encoded', 'time_encoded']


def preprocess_text(text_data):
    """
    Preprocesses raw CSV text data into a DataFrame ready for inference.

    Args:
        text_data (str): A string containing the log data in CSV format.

    Returns:
        pandas.DataFrame: A DataFrame with the required columns for the model,
                          including calculated and encoded features.
    """
    # Use StringIO to read the string data as a file
    data = StringIO(text_data)
    df = pd.read_csv(data)

    # --- Feature Engineering ---
    # You need the understanding of the training processes to change stuff here
    # 1. Calculate log-transformed byte counts
    # Using np.log1p is safer as it handles zeros correctly (log(1+x))
    df['bytes_in_log'] = np.log1p(df['bytes_in'])
    df['traffic_intensity_log'] = np.log1p(df['bytes_in'] + df['bytes_out'])

    # --- Encoding ---
    # In a real-world scenario, you would load pre-fitted encoders.
    # For this example, we fit the encoders on the sample data.

    # 3. Encode 'src_ip'
    le_src_ip = LabelEncoder()
    df['src_ip_encoded'] = le_src_ip.fit_transform(df['src_ip'])
    # 4. Encode 'src_ip_country_code'
    le_country_code = LabelEncoder()
    df['src_ip_country_code_encoded'] = le_country_code.fit_transform(df['src_ip_country_code'])

    # 5. Encode 'time'
    # This assumes 'time' is treated as a categorical feature.
    # Another approach would be to convert it to a numerical timestamp.
    le_time = LabelEncoder()
    df['time_encoded'] = le_time.fit_transform(df['time'])

    # --- Final DataFrame ---
    # Select only the columns required by the model
    final_columns = [
        'creation_time',
        'end_time',
        'traffic_intensity_log',
        'bytes_in_log',
        'src_ip_encoded',
        'src_ip_country_code_encoded',
        'time_encoded'
    ]

    return df[final_columns]

# --- Uncomment to test ---
# # Call the function with the sample text
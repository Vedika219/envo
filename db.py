import sqlite3


def get_connection():
    connection = sqlite3.connect('nature_intelligence.db')
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def init_db():
    connection = get_connection()
    try:
        connection.execute("""CREATE TABLE IF NOT EXISTS datasets(
id INTEGER PRIMARY KEY ,
name TEXT NOT NULL,
description TEXT ,
source_url TEXT ,
source TEXT ,
acquisition_method TEXT,
update_frequency TEXT,
created_at TEXT
)""")

        connection.execute("""
    CREATE TABLE IF NOT EXISTS variables (
        id INTEGER PRIMARY KEY,
        variable_name TEXT NOT NULL,
        description TEXT,
        UNIQUE(variable_name)
    )
""")

        connection.execute("""
CREATE TABLE IF NOT EXISTS dataset_variables (
    dataset_id INTEGER,
    variable_id INTEGER,
    unit TEXT,
    PRIMARY KEY (dataset_id, variable_id),
    FOREIGN KEY (dataset_id) REFERENCES datasets(id),
    FOREIGN KEY (variable_id) REFERENCES variables(id)
);
""")

        connection.execute("""
    CREATE TABLE IF NOT EXISTS dataset_versions (
        id INTEGER PRIMARY KEY,
        dataset_id INTEGER NOT NULL,
        row_count INTEGER,
        column_count INTEGER,
        version INTEGER,
        file_size INTEGER,
        file_path TEXT,
        retrieved_at TEXT,
        checksum TEXT,
        observed_to TEXT,
        observed_from TEXT,
        UNIQUE(dataset_id , version),
        FOREIGN KEY (dataset_id) REFERENCES datasets(id)
    );
""")

        connection.execute("""
    CREATE TABLE IF NOT EXISTS ingestion_logs (
        id INTEGER PRIMARY KEY,
        dataset_id INTEGER NOT NULL,
        version_id INTEGER,
        attempted_at TEXT,
        status TEXT,
        message TEXT,
        FOREIGN KEY (dataset_id) REFERENCES datasets(id),
        FOREIGN KEY (version_id) REFERENCES dataset_versions(id)
    );
""")

        connection.execute("""
    CREATE TABLE IF NOT EXISTS data_quality_reports (
        id INTEGER PRIMARY KEY,
        version_id INTEGER NOT NULL,
        checked_at TEXT,
        status TEXT,
        missing_values INTEGER,
        duplicate_records INTEGER,
        invalid_values INTEGER,
        report_details TEXT,
        FOREIGN KEY (version_id) REFERENCES dataset_versions(id)
    );
""")

        connection.execute("""
CREATE TABLE IF NOT EXISTS data_quality_issues (
    id INTEGER PRIMARY KEY,
    report_id INTEGER NOT NULL,
    variable_id INTEGER,
    issue_type TEXT NOT NULL,
    affected_count INTEGER,
    severity TEXT,
    details TEXT,
    FOREIGN KEY (report_id) REFERENCES data_quality_reports(id),
    FOREIGN KEY (variable_id) REFERENCES variables(id)
);
""")

        connection.execute("""
    CREATE TABLE IF NOT EXISTS processing_logs (
        id INTEGER PRIMARY KEY,
        version_id INTEGER NOT NULL,
        operation TEXT NOT NULL,
        attempted_at TEXT,
        status TEXT,
        records_before INTEGER,
        records_after INTEGER,
        output_file_path TEXT,
        message TEXT,
        FOREIGN KEY (version_id) REFERENCES dataset_versions(id)
    );
""")

        connection.execute("""
    CREATE TABLE IF NOT EXISTS environmental_findings (
        id INTEGER PRIMARY KEY,
        title TEXT NOT NULL,
        description TEXT,
        domain TEXT NOT NULL,
        finding_type TEXT NOT NULL,
        location_name TEXT,
        latitude REAL,
        longitude REAL,
        detected_at TEXT,
        significance TEXT,
        status TEXT
    );
""")

        connection.commit()
    finally:
        connection.close()


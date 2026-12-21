print("Run script03");

CREATE TABLE tab_03 (
    col_01 INT NOT NULL,
    col_02 VARCHAR(50) NOT NULL,
    col_03 VARCHAR(200),
    col_04 VARCHAR(50) NOT NULL,
    col_05 VARCHAR(50),
    col_06 INT,
    col_07 VARCHAR(1) NOT NULL,
    col_08 DATE NOT NULL,
    col_09 TIMESTAMP NOT NULL,
    col_10 TIMESTAMP NOT NULL
);

print("Run script03");

CREATE INDEX idx_03_01 ON tab_03 (col_01);
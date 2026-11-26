PRAGMA user_version = 1;
CREATE TABLE balance (
    source TEXT NOT NULL CHECK(source IN ('book','count')),
    bin TEXT NOT NULL,
    sku TEXT NOT NULL,
    units INTEGER NOT NULL CHECK(units >= 0),
    PRIMARY KEY(source, bin, sku)
);

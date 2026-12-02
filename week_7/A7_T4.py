########################################################
# Task A7_T4
# Developer: Nguyen Cat Duc Khiem
# Date: 2026-11-13
########################################################

DELIMITER = ";"

class Timestamp:
    weekday = ""
    hour = 0
    consumption = 0.0
    price = 0.0

def read_timestamps(PFilename: str, PTimestamps: list[Timestamp]) -> None:
    print('Reading file "{}".'.format(PFilename))
    PTimestamps.clear() # clear PTimestamps just in case
    with open(PFilename, "r", encoding="utf-8") as Filehandle:
        Filehandle.readline() # skip first line
        for Line in Filehandle:
            Row = Line.rstrip()
            if len(Row) == 0: # skip empty line
                continue
            Column = Row.split(DELIMITER)
            TIMESTAMP = Timestamp()
            TIMESTAMP.weekday = Column[0]
            TIMESTAMP.hour = int(Column[1])
            TIMESTAMP.consumption = float(Column[2])
            TIMESTAMP.price = float(Column[3])
            PTimestamps.append(TIMESTAMP)
            Column.clear()
    return None

def display_timestamp(PTimestamps: list[Timestamp]) -> None:
    print("Electricity usage:")
    for TIMESTAMP in PTimestamps:
        Total = TIMESTAMP.consumption * TIMESTAMP.price
        print(" - {} {:02d}:00, price {:.2f}, consumption {:.2f} kWh, total {:.2f} €".format(
            TIMESTAMP.weekday, TIMESTAMP.hour, TIMESTAMP.price, TIMESTAMP.consumption, Total))
    return None

def main():
    timestamps: list[Timestamp] = []
    print("Program starting")
    Filename = input("Insert filename: ")
    read_timestamps(Filename, timestamps)
    display_timestamp(timestamps)
    timestamps.clear()
    print("Program ending")
    return None

main()

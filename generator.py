import random
from encoding import encode_float64_to_base64
from record import Record

def generate_records_file(filename, num_records):
    with open(filename, 'w') as f:
        for _ in range(num_records):
            values = [random.uniform(-1000, 1000) for _ in range(6)]
            record = Record(*values)
            f.write(record.to_bytes() + '\n')

generate_records_file("records.txt", 10)

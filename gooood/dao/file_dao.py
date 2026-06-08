import logging
import pandas as pd
import json

logger = logging.getLogger(__name__)


class File(object):

    def __init__(self):
        pass

    def write_json(self, filename, data_list):
        with open(f'../docs/{filename}.json', 'w') as f:
            for item in data_list:
                json.dump(item, f)
                f.write("\n")

    def write(self, filename, data_list, columns_list):
        filename = f'../docs/{filename}.csv'
        try:
            frame = pd.DataFrame(
                data_list,
                columns=columns_list
            )
            frame.to_csv(filename)
        except Exception:
            logger.exception("Failed to write CSV: %s", filename)
            raise
        return True

    def read(self, filename):
        filepath = f'../docs/{filename}.csv'
        try:
            frame = pd.read_csv(filepath)
        except Exception:
            logger.exception("Failed to read CSV: %s", filepath)
            raise
        return frame

# Book notes

## Logging

| Level    | Logging function   | Description                                                                                                                    |
|----------|--------------------|--------------------------------------------------------------------------------------------------------------------------------|
| DEBUG    | logging.debug()    | The lowest level, used for small details. Usually, you’ll care about these messages only when diagnosing problems              |
| INFO     | logging.info()     | Used to record information about general events in your program or to confirm that it’s working at various points              |
| WARNING  | logging.warning()  | Used to indicate a potential problem that doesn’t prevent the program from working but might do so in the future               |
| ERROR    | logging.error()    | Used to record an error that caused the program to fail to do something                                                        |
| CRITICAL | logging.critical() | The highest level, used to indicate a fatal error that has caused, or is about to cause, the pro gram to stop running entirely |

## The Augmented Assignment Operators

| Augmented assignment statement | Equivalent assignment statement |
|--------------------------------|---------------------------------|
| spam += 1                      | spam = spam + 1                 |
| spam -= 1                      | spam = spam - 1                 |
| spam *= 1                      | spam = spam * 1                 |
| spam /= 1                      | spam = spam / 1                 |
| spam %= 1                      | spam = spam % 1                 |

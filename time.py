import time

user_input = input ("insert time to count down (h:m:s): ")

hours,minutes,seconds = map(int, user_input.split(":"))

total_seconds = hours * 3600 + minutes * 60 + seconds

while total_seconds >= 0:
  h = total_seconds // 3600
  m = (total_seconds % 3600) // 60
  s = total_seconds % 60

  h_str = str(h).zfill(2)
  m_str = str(m).zfill(2)
  s_str = str(s).zfill(2)

  print(f"{h_str}:{m_str}:{s_str}")

  time.sleep(1)

  total_seconds -= 1

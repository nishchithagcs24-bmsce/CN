def crc_division(data: str, generator: str) -> str:
  data_list = list(data)
  gen_len = len(generator)
  data_len = len(data_list)

  for i in range(data_len - gen_len + 1):
    if data_list[i] == "1":
      for j in range(gen_len):
        data_list[i + j] = "0" if data_list[i + j] == generator[j] else "1"

  return "".join(data_list)


def main():
  generator = input("Enter the generation polynomial:\n").strip()
  gen_len = len(generator)
  print(f"Generator polynomial is CRC-CCITT: {generator}")

  message = input("Enter the message:\n").strip()
  msg_len = len(message)

 
  temp = message + "0" * (gen_len - 1)
  print("\nMessage polynomial appended with zeros:")
  print(temp)

  remainder_result = crc_division(temp, generator)

  checksum = remainder_result[msg_len:]
  print("Checksum (remainder):")
  print(checksum)

  
  transmitted_message = message + checksum
  print("\nMessage with checksum appended:")
  print(transmitted_message)

 
  received = input("Enter the received message:\n").strip()

  
  check_result = crc_division(received, generator)


  remainder = check_result[len(received) - gen_len + 1 :]
  if "1" in remainder:
    print("Received polynomial contains error")
  else:
    print("Received polynomial is error-free")


if __name__ == "__main__":
  main()




def open_doll(doll_number):
    if doll_number == 0:
      print("All dolls are open! ")
    else:
        print(f"Opening doll number {doll_number}")
        open_doll(doll_number - 1)

open_doll(5)
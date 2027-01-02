charname=input("Enter the name of the character:")
health=int(input("Enter the health of the character:"))
attack_damage=int(input("Enter the attack damage of the character:"))
armor=int(input("Enter the armor of the character:"))
enemy_damage=int(input("How much damage does the enemy deal:"))
actual_damage=enemy_damage-armor
remaining_health=health-actual_damage
print("========================\n      CHARACTER\n========================\nName:",charname)
print("Attack:",attack_damage,"\nArmor:",armor,"\nHealth remaining:",remaining_health,"\n========================")
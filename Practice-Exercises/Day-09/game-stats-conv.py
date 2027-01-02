health="100"
damage="27"
healing="12"
print("Starting health=",health)
health_after_damage=int(health)-int(damage)
print("After damage=",health_after_damage)
health_after_healing=health_after_damage+int(healing)
print("After healing=",health_after_healing)
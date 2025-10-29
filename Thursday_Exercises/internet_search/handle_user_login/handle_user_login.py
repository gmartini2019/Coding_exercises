import json 
import aiofiles

async def change_user(new_username : str):
    user = ""
    async with aiofiles.open("/Users/giuliomartini/Desktop/CODING_EXERCISE/Thursday_Exercises/3/current_user.json", "w") as file:
        user = await file.read()
    
    user = json.loads(user)
    previous_user = user["current_user"]
    
    print(f"Changing user from user from {previous_user} to {new_username}")

    user['current_user'] = new_username
    
    async with aiofiles.open("/Users/giuliomartini/Desktop/CODING_EXERCISE/Thursday_Exercises/3/current_user.json", "w") as file:
        await file.write(json.dumps(user, indent=4))

    return {"message" : f"Changing user from user from {previous_user} to {new_username}"}


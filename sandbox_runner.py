import os

print("Starting sandbox...")
os.system("docker start sandbox_project")

print("Running program inside sandbox...")
os.system("docker exec sandbox_project python -c \"print('Secure Execution')\"")

print("Stopping sandbox...")
os.system("docker stop sandbox_project")
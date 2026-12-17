'''from src.llm_client import ask_llm

def main():
    prompt = """
    What are the risks of running a Kubernetes Container
    in root?
    """

    answer = ask_llm(prompt)

    print("\nAI Security Review:\n")
    print(answer)

if __name__ == "__main__":
    main()
'''

'''
from src.llm_client import ask_llm

def main():
    questions = {
        "What is Terraform state?",
        "What is Kubernetes RBAC?",
        "What is GitOps?"
    }

    for question in questions:
        print("\nQuestion:", questions)

        answer = ask_llm(question)
        
        print("\nAI Response:\n")
        print(answer)
        print("-" * 50)

if __name__ == "__main__":
    main()
'''

#from src.llm_client import ask_llm
'''
def main():
    resource = {
        "name": "nginx",
        "type": "deployment",
        "environment": "production",
        "replicas": 3
    }

    namespace = resource.get("namespace", "default")

    print(namespace)
    print("Name:", resource["name"])
    print("Type:", resource["type"])
    print("Environment", resource["environment"])
    print("Replicas:", resource["replicas"])

if __name__ == "__main__":
    main()

'''
'''
import json
import resource

resource = {
    "name": "nginx",
    "type": "deployment",
    "environment": "production",
    "replicas": 3,
    "privileged": False
}

json_output = json.dumps(resource, indent=4)

print(json_output)

'''

import json
import resource
from src.llm_client import ask_llm

def main():

    resources = [
        {
            "name": "nginx",
            "type": "deployment",
            "runAsRoot": True,
            "replicas": 1
        },
        {
            "name": "backend",
            "type": "deployment",
            "privileged": True,
            "replicas": 2
        },
        {
            "name": "database",
            "type": "statefulset",
            "persistentStorage": False
        }
    ]

    for resource in resources:
        resource_json = json.dumps(resource, indent=4)

        prompt = f"""
        Review the following infrastructure resource.

        Identify:
        1. Security risks
        2. Reliability issues
        3. Recommended remediation

        Resource:
        {resource_json}
        """

        answer = ask_llm(prompt)

        print(f"\nReviewing: {resource['name']}")
        print(answer)
        print("=" * 60)

if __name__ == "__main__":
    main()
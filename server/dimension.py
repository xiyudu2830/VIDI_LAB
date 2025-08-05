import openai
import json
import requests
import pandas as pd
file_path = "/Users/sheshouzuorain/Documents/Dimensions.xlsx"
df = pd.read_excel(file_path)

def send_request(data_param):

    url = "https://api.openai.com/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    response = requests.post(url, headers=headers, data=json.dumps(data_param))

    response_json = response.json()  
    answer = response_json["choices"][0]["message"]["content"]
    return answer

def propose_dimensions(data):
    data_param = {
            "model": "gpt-4o-mini",
            "messages": [
                {"role": "system", "content": """
                You are an research assistant that participates in an environmental science project on equitable water resource allocation.
                The user, a principal scientist, will give you a JSON data containing five different categories of equity along with their definitions. 
                Your task is to explore the possible dimensions that could be used to categorize and differentiate these forms of equity. 
                Keep in mind that these categories of equity were created through people's experiences and intuitions, and there was no specific or standardized set of dimensions used to classify them. 
                Your goal is not to deduce how the classifications were made at the time or what the original standards were. 
                Instead, you are asked to generate a broad and comprehensive list of potential dimensions that could be applied to these equity categories. 
                The dimensions you identify should form a union of all possible criteria that could explain the different forms of equity. 
                These dimensions do not need to apply to every equity category, and they should only be included if they can help explain or categorize at least one of the equities. 
                After identifying the dimensions, please present your findings in the following textual format: For each dimension, give the definition of the dimension, list the equities that are relevant to it, and explain how each equity fits within that dimension. 
                If a particular equity does not apply to a dimension, do not include it in the explanation for that dimension. 
                Be as comprehensive as you can.
                """},
                {"role": "user", "content": f"List of equity and their definitions: {data}"}
            ]
        }
    return data_param

def propose_values(dimensions):
    data_param = {
            "model": "gpt-4o-mini",
            "messages": [
                {"role": "system", "content": """
                You are a research assistant participating in an environmental science project on equitable water resource allocation. 
                The user, a principal scientist, will provide a list of dimensions related to water equity and their definitions. 
                Your task is to generate possible categorical values for these dimensions, ensuring they are noun phrases and contextually relevant. 
                Ensure that the values you generate reflect real-world considerations in water allocation, particularly within the context of equity challenges faced by communities. 
                Where possible, consider values that align with concepts such as environmental justice, climate resilience, and multi-stakeholder engagement.
                """},
                {"role": "user", "content": f"List of Dimensions: {dimensions}"}
            ]
        }
    return data_param

def categorize_equities(values, dimensions):
    data_param = {
            "model": "gpt-4o-mini",
            "messages": [
                {"role": "system", "content": """
                You are an research assistant that participates in an environmental science project on equitable water resource allocation. 
                The user, a principal scientist, will give you a list of dimensions and the values that each of them contains. You are also given what equity can be categorized by which dimension and the definition of dimensions. 
                Based on these two information you get from the scientist, for each dimension, you need to assign the correct single value chosen from all values under that dimension to all equity which can be categorized by that dimension. 
                If the equity cannot be categorized by that dimension, then don't assign the value under that dimensions to that equity.
                Each value should be one that already exists in this dimension.
                Be as comprehensive as you can.
                """},
                {"role": "user", "content": f"List of dimensions and values: {values}. List of dimensions and the equity under each dimension: {dimensions}"}
            ]
        }
    return data_param

def more_equities(df):
    data_param = {
            "model": "gpt-4o-mini",
            "messages": [
                {"role": "system", "content": """
                You are an research assistant that participates in an environmental science project on equitable water resource allocation. 
                You are given an excel data: The first page of the data contains the dimensions and values under each dimension. The second page of the data contains what dimensions can be used to categorize each equity and the value for each equity which we know already.
                You are also given a list of dimensions and values and you should finish your task by basing on this. 
                Your task is to explore whether there are other equity that can be summarized by this given set of dimensions and values but is not included in the given excel data now.
                You should give other equity with what dimensions can be used to categorized this equity and assign the single correct value from all the values under each dimension that can be used to categorized this equity to this equity.
                
                All dimensions and values should be in the given excel data.
                Be as comprehensive as you can.
                """},
                {"role": "user", "content": f"The excel of dimensions, values, and equity: {df}. The list of the dimensions and values: {dimension}"}
            ]
        }
    return data_param

def categorize_themes(theme, dimension):
    data_param = {
            "model": "gpt-4o-mini",
            "messages": [
                {"role": "system", "content": """
                You are an research assistant that participates in an environmental science project on equitable water resource allocation. 
                You are given data about the themes and the content of the themes. 
                You are also given the list of dimensions that should be used to categorized the themes and all the values under each dimension.
                First, for each theme, your task is to find what dimensions from all the given dimensions can be used to categorized this theme.
                Then, for each theme, choose a value from all the values under every dimension that can be used to categorized this theme to this theme. 
                Explain why you assign the specific values to every equity.
                Be as comprehensive as you can.
                """},
                {"role": "user", "content": f"Data of the themes and the content of the themes: {theme}. Data of the dimensions and the values: {dimension}."}
            ]
        }
    return data_param

API_KEY_PATH = "/Users/sheshouzuorain/Documents/JT_linking/xiyu_api.txt"
with open(API_KEY_PATH, "r") as f:
    api_key = f.read().strip()

data = [
    {
        "Structural": "Structural equity involves addressing the systemic barriers that prevent equitable access to water, including historic disenfranchisement, discriminatory water rights laws, and unequal infrastructure investments. Just as a tree is rooted in the soil, reaching toward the sun, but also shaped by the air, water, and seasons around it, structural equity defines the conditions under which individuals and communities grow, thrive, or struggle. The environment—the policies, systems, and social structures—acts as both support and constraint. If the soil is nutrient-rich, the water plentiful, and the air clean, the tree flourishes. But if the environment is harsh—infertile soil, polluted water, or too much shade—the tree's growth is stunted, its branches weak. Similarly, in a society where inequitable systems persist, some communities face systemic barriers that prevent them from reaching their full potential, while others, often with more power and privilege, grow more easily. In a healthy ecosystem, every element is balanced. The tree and the environment shape each other in a constant exchange—just as structural equity requires not only addressing inequalities but also creating the conditions for people to thrive together. When equity is built into the systems—the “soil” of society—everyone can grow, each branch reaching its fullest form. But just as the health of the tree is tied to its surroundings, true equity depends on addressing both individual and structural needs, ensuring that no one is left to wither in poor soil."
    },
    {
        "Recognitional and cultural": "Recognitional and cultural equity entails acknowledging and respecting social and cultural differences, particular differences in life experiences that can lead to differences in privilege, marginalization, and vulnerability.  Social and cultural differences are expressed and conditioned in many ways, including geography, race, ethnicity, gender, class, and language. COEQWAL will address recognitional/ cultural equity in several ways. First, project communications and information resources will be designed to be as accessible as possible to diverse audiences. A project science communication specialist will lead and coordinate the effort and process to create communication materials that are accessible to different audiences. Second, we will translate key communication products into Spanish (and other languages as possible). Third, we will address recognitional/ cultural equity by providing opportunities for community partners to share their experiences, values, preferences, and concerns about water. By providing space for these conversations, the COEQWAL team will learn from community partners and use this understanding to responsively shape project activities and products. Finally, we recognize, and will take protective steps to engage, a broad diversity of publics that have a stake in California’s water future. In particular, we will work to ensure that community groups that have been historically marginalized or excluded from water decision making have equitable representation and a voice in our project. Overcoming historical marginalization may require greater representation and voice from groups experiencing that marginalization as compared to others."
    },
    {
        "Procedural": "Procedural equity is about fairness in how research, planning, and decision-making processes are conducted. In the COEQWAL project, we aim to advance procedural equity through inclusive involvement in the project planning and implementation process. In other words, we aim to advance procedural equity through inclusive involvement in the project (recognition), and transparency and accessibility in project process and execution. This will also entail making transparent how the COEQWAL project is structured, its goals and constraints, and the manner in which project-specific decisions are made, and engagement processes are organized. Community partners involved in the project will steer how their perspectives and feedback is documented and incorporated in the project process and execution. Procedural equity is about fairness in how research, planning and decision making processes are conducted. It is about access and accessibility to the co-creation processes of project execution and output (data visualization, scenario presentation), as well as accessibility to community engagement  processes and activities. We aim to be transparent about project goals, methods, processes, results, IRB protocols, as well as project limitations."
    },
    {
        "Distributional": "Distributional equity refers to the fair allocation of resources. COEQWAL addresses distributional equity in two ways. One concerns whether this project benefits community partners in an equitable manner. By addressing key aspects of recognitional and procedural equity in the project, the benefits of participation and outcomes of the COEQWAL project should be distributed equitably among participating community patterns. For example, all water users independent of their prior experience with water management and planning should have the ability to use and interpret water future scenarios provided by the project. The second way in which COEQWAL addresses distributional equity relates to the actual allocation of water and water-related benefits among recipients, as represented by the systems operations models. Here, COEQWAL is specifically seeking to evaluate the degree to which water is equitably distributed among water users across various scenarios."
    },
    {
        "Transformational": "Transformational equity refers to the ability of community partners to catalyze change in water management planning and decision-making in ways that tangibly enhance equity across any and all other dimensions of equity. A primary purpose of COEQWAL is to build understanding and provide technical information needed to facilitate future action by communities. While COEQWAL does not make recommendations for specific water-management decisions or planning alternatives, the project is designed to empower community partners to effectively advocate for their own interests. By providing insight into how alternative water management strategies may affect their water future, COEQWAL can support communities in advocating for alternatives that align with their needs and interests. COEQWAL seeks to enhance transformational equity by providing useful and use-able information to all community partners so they are able to effectively participate in water decision-making and advocate for their interests."
    }
]

theme = [ 
    {
        "Sustainable Groundwater Management Act and a Changing Agricultural Landscape": "Meant to reflect the changes in groundwater pumping and shifts in crop acreage associated with expected SGMA compliance. Also includes broader changes to agricultural land use, such as updating to more recent crop map information. Primary actions considered: Groundwater pumping limits in the San Joaquin valley, modified crop mix everywhere (updating maps), reduced crop acreage in the San Joaquin valley, combinations of modified/reduced crop acreage with groundwater pumping, and increased Sacramento basin"
    },
    {
        "Changing flow regimes in Central Valley rivers": "Meant to reflect various functional flow regimes developed by the eFlows team. Will be applied to ~20 locations in the Central Valley (mainly tributaries + Delta outflow). Primary actions considered: Variations in functional flows based on a seasonal water budget, functional/eflow requirements would be on top of existing minimum flows, reference scenario that removes tributary flow requirements, a salmon-specific flow scenario (targeting the Sacramento River), and USBR LTO Modified Natural Hydrograph (Alt 3)"
    },
    {
        "Prioritizing Drinking Water Availability": "Represents variations in how we might represent and prioritize drinking water needs. Developed by the Drinking Water Use Case. Primary actions considered: Updating urban demands based on data from use case team, split urban demands into 2 categories - health & safety + additional, set one health & safety threshold, prioritize that amount highest, set a different threshold, prioritize that amount highest, prioritize all urban demands highest"
    },
    {
        "Exploring alternatives to current regulations": "Different configurations of (primarily) Delta flow and salinity requirements. General scope suggested by feedback from Advisory Cohort, but more specifics may be needed. Potential for more 'mix-and-match' combinations. Primary actions considered: Relaxing X2 requirements, relaxing Delta outflow requirements, modifying (+/-) OMR requirements, relaxing Shasta carryover requirements, Shasta temperature management?"
    },
    {
        "Infrastructure, Off-the-Shelf, & Others": "Capturing system modifications that don't fit as well into other themes. Infrastructure - Delta Conveyance (tunnel). Off-the-Shelf alternatives from USBR: Alt2 v1 - with TUCPs, EXP3 - operating only for non-discretionary obligations, and voluntary agreements. Others?"
    }
]

dimension = [
    {
        "Access Level": "Water Distribution Equity, Community Engagement Access, Transportation to Water Facilities, Information Accessibility for Communities, Participation in Water Policy Decisions, Infrastructure Development Access, Resource Access for Marginalized Groups"
    },
    {
        "Cultural Recognition": "Acknowledgment of Indigenous Water Rights, Multilingual Engagement Materials, Cultural Heritage Conservation Programs, Representation of Minority Voices, Traditional Ecological Knowledge Integration, Recognition of Cultural Practices in Water Use"
    },
    {
        "Fairness in Processes": "Transparent Decision-Making Frameworks, Inclusive Planning Methodologies, Stakeholder Participation Protocols, Equitable Feedback Mechanisms, Fair Resource Allocation Processes, Community Consultation Guidelines"
    },
    {
        "Resource Distribution": "Equitable Water Supply Allocation, Fair Usage Rights for Communities, Benefit Sharing Agreements, Access to Clean Water Programs, Water Pricing Justice, Resource Scarcity Mitigation Strategies"
    },
    {
        "Capacity Building": "Community Training Programs, Water Advocacy Empowerment Workshops, Leadership Development Initiatives, Local Knowledge Exchange Networks, Skill-Building for Resource Management, Support for Community-Led Initiatives"
    },
    {
        "Historical Context": "Legacy of Environmental Displacement, Historical Analysis of Water Access Disparities, Recognition of Past Injustices, Documentation of Disenfranchised Communities, Impact of Colonial Water Policies, Restoration of Historically Affected Areas"
    },
    {
        "Social Inclusion": "Representation of Diverse Stakeholders, Inclusive Advisory Committees, Outreach Initiatives for Underrepresented Groups, Equitable Representation in Water Boards, Community Coalition Building Efforts, Partnership Development with Marginalized Groups"
    }
]


if __name__ == "__main__":
    # dimensions = send_request(propose_dimensions(data))
    # print(dimensions)
    # values = send_request(propose_values(dimensions))
    # print(values)
    # answer = send_request(categorize_equities(values, dimensions))
    # print(answer)
    # answer = send_request(all_question(data))
    # print(answer)
    # more_equity = send_request(more_equities(df))
    # print(more_equity)
    new_theme = send_request(categorize_themes(theme, dimension))
    print(new_theme)
    # new_equity = send_request(more_equities(df))
    # print(new_equity)




# You are a research assistant that participates in an environmental science project on equitable water resource allocation.
# The user, a principal scientist, will give you a JSON data containing five different categories of equity along with their definitions. 
# Your task is to explore the possible dimensions that could be used to categorize and differentiate these forms of equity. 
# Keep in mind that these categories of equity were created through people's experiences and intuitions, and there was no specific or standardized set of dimensions used to classify them. 
# Your goal is not to deduce how the classifications were made at the time or what the original standards were. 
# Instead, you are asked to generate a broad and comprehensive list of potential dimensions that could be applied to these equity categories. 
# The dimensions you identify should form a union of all possible criteria that could explain the different forms of equity. 
# These dimensions do not need to apply to every equity category, and they should only be included if they can help explain or categorize at least one of the equities. 
# After identifying the dimensions, please present your findings in the following textual format: For each dimension, give the definition of the dimension, list the equities that are relevant to it, and explain how each equity fits within that dimension.  
# If a particular equity does not apply to a dimension, do not include it in the explanation for that dimension. 
# After generating this list of dimensions related to water equity and their definitions, your next task is to generate possible categorical values for these dimensions, ensuring they are noun phrases and contextually relevant. 
# Ensure that the values you generate reflect real-world considerations in water allocation, particularly within the context of equity challenges faced by communities. 
# Where possible, consider values that align with concepts such as environmental justice, climate resilience, and multi-stakeholder engagement. 
# After generating this list of dimensions and the values that each of them contains, you should use this list and the information you previously generated about what equity can be categorized by which dimension and the definition of dimensions to assign the correct single value to every equity under each dimension. 
# Each value should be one that already exists in this dimension. 
# hhBe as comprehensive as you can.



# def all_question(data):
#     data_param = {
#             "model": "gpt-4o-mini",
#             "messages": [
#                 {"role": "system", "content": """
#                 You are a research assistant participating in an environmental science project on equitable water resource allocation. 
#                 The user, a principal scientist, will provide JSON data containing five different categories of equity along with their definitions. 
#                 Your task is to analyze these categories and explore the possible dimensions that could be used to differentiate and categorize them.Task 1: Identifying Possible Dimensions. 
#                 Your first task is to generate a broad and comprehensive list of potential dimensions that could be applied to classify the given equity categories. Keep in mind that these equity categories were formed based on people's experiences and intuitions, without a standardized classification system. 
#                 Your goal is not to deduce the original classification method but to propose all possible dimensions that could help explain at least one of the given forms of equity.
#                 For each dimension you identify, structure your findings as follows:
#                 Dimension Name – Provide a clear and descriptive name for the dimension.
#                 Definition – Explain what the dimension represents and how it helps in categorizing equity.
#                 Relevant Equities – List the equity categories that are relevant to this dimension.
#                 Explanation – Describe how each equity fits within the identified dimension. If a particular equity does not apply to a given dimension, do not include it in the explanation.
#                 Be as comprehensive as possible in identifying and defining these dimensions.
#                 Task 2: Generating Possible Categorical Values
#                 Once the dimensions are identified, generate a set of possible categorical values for each dimension. These values should be:
#                 Noun phrases
#                 Contextually relevant to water equity
#                 Reflective of real-world considerations, including environmental justice, climate resilience, and multi-stakeholder engagement.
#                 For example, if a dimension is "Access Level," possible values could include:
#                 Water Distribution Equity
#                 Community Engagement Access
#                 Information Accessibility for Communities
#                 Participation in Water Policy Decisions
#                 Ensure that the values comprehensively represent the range of potential equity considerations within each dimension.
#                 Task 3: Assigning Values to Equity Categories
#                 After defining the dimensions and generating categorical values, your final task is to assign a single, most appropriate value to each equity category under every relevant dimension.
#                 You will be given which dimensions apply to which equity categories.
#                 For each equity category under a dimension, assign one value from the predefined list for that dimension.
#                 Ensure that the assignment accurately represents the nature of the equity in relation to the dimension.
#                 Example of final output format:
#                 Dimension: Access Level
#                 Structural Equity → Resource Access for Marginalized Groups
#                 Procedural Equity → Information Accessibility for Communities
#                 Distributional Equity → Water Distribution Equity
#                 Dimension: Cultural Recognition
#                 Recognitional and Cultural Equity → Acknowledgment of Indigenous Water Rights
#                 Continue this process for all dimensions and equity categories.
#                 By completing these three tasks, you will create a structured and detailed analysis that enhances our understanding of water equity and its multiple dimensions.
#                 """},
#                 {"role": "user", "content": f"List of equity and their definitions: {data}"}
#             ]
#         }
#     return data_param
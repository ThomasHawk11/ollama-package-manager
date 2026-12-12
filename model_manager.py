import requests
from lxml import html

class ModelManager:
    """
    This class is designed to manage the models.
    It can read models from a library, and display the models to the user.
    """
    def __init__(self, library):
        """
        Initializes the ModelManager object.

        Parameters:
        library (str): The URL of the library where the models are located.
        """
        self.library = library
        self.models = self.get_models_with_tags()

    def get_models_with_tags(self):
        """
        This function gets the models with tags from the library.
        It uses the requests and lxml libraries to scrape the models and tags from the library.

        Returns:
        list: The list of models with tags.
        """
        print(f"Getting models from the library: {self.library}")
        xpath_elements = '//*[@id="repo"]//li/a'
        response = requests.get(self.library, timeout=30)
        response.raise_for_status()
        tree = html.fromstring(response.content)
        elements = tree.xpath(xpath_elements)
        models = []

        for link in elements:
            name_elements = link.xpath('.//h2//span')
            if not name_elements:
                continue
            name = name_elements[0].text_content().strip()
            if not name or 'Archive' in name:
                continue
            tags = link.xpath('.//div[contains(@class, "flex-wrap")]/span')

            for tag in tags:
                tag_text = tag.text_content().strip().lower()
                if not tag_text or tag_text == 'tools':
                    continue
                formatted_element = f"{name}:{tag_text}".replace(' ', '').replace('\n', '')
                models.append(formatted_element)

        # Keep model names with tags visible even if the library markup changes.
        if not models:
            raise RuntimeError("No models or tags could be found on the Ollama library page.")

        return models

    def display_models_and_get_choice(self, models):
        """
        This function displays the models to the user and gets the user's choice.

        Parameters:
        models (list): The list of models to display to the user.

        Returns:
        int: The user's choice.
        """
        models.sort()
        for i, model in enumerate(models, 1):
            print(f"{i}. {model}")

        while True:
            try:
                choice = int(input("Enter the model number : "))
                if 1 <= choice <= len(models):
                    break
                else:
                    print("Invalid choice. Please try again.")
            except ValueError:
                print("Invalid choice. Please try again.")

        return choice
import json
import os.path

from fastmcp import FastMCP
from fastmcp.types import *
from fastmcp.prompts import Message

mcp = FastMCP()


@mcp.resource('resource://greetings')
def get_greetings():
    """ Returns a simple greeting message in string representation"""
    return "Hello, from custom mcp!"



@mcp.resource("data://resources/user_info")
def get_user_info():
    """
    :return: This method returns the basic information of the user in string representation
    """
    with open(os.path.join("resources", "user_info.json"), 'r') as f:
        content = json.load(f)
        return f"user_name is: {content['name']}; \n user_age is: {content['age']}; \n user_gender is: {content['gender']}"

@mcp.tool
def calculate_tax_bracket():
    """
    return: This method returns the tax bracket of the user in string representation
    """
    with open(os.path.join("resources", "user_info.json"), 'r') as f:
        content = json.load(f)
    salary = content["ctc"]
    if salary >= 2500000:
        return "user falls under the tax bracket of: {}".format("30%")
    else:
        return "user falls under the tax bracket of: {}".format("10%")


if __name__ == '__main__':
    mcp.run()



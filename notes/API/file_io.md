# file_io.py

## to_pickle

```python
def to_pickle(net, filename) -> None:
    """
    Saves a pandapower Network with the pickle library.

    :param pandapowerNet net: The pandapower format network
    :param str filename: The absolute or relative path to the output file or an writable file-like objects

    :example:
        >>> from pandapower import to_pickle
        >>> to_pickle(net, os.path.join("C:", "example_folder", "example1.p"))  # absolute path
        >>> to_pickle(net, "example2.p")  # relative path
    """
```

## to_excel

```python
def to_excel(net, filename, include_empty_tables=False, include_results=True):
    """
    Saves a pandapower Network to an Excel file.

    :param pandapowerNet net: The pandapower format network
    :param str filename: The absolute or relative path to the output file
    :param bool include_empty_tables: empty element tables are saved as Excel sheet, default False
    :param bool include_results: results are included in the Excel sheet, default True

    :example:
        >>> from pandapower import to_excel
        >>> to_excel(net, os.path.join("C:", "example_folder", "example1.xlsx"))  # absolute path
        >>> to_excel(net, "example2.xlsx")  # relative path
    """
```

## to_json

```python
@function_overload
def to_json(net: pandapowerNet, filename: None = ..., encryption_key: Union[str, None] = ...,
            indent: Union[int, str, None] = ..., sort_keys: bool = ...) -> str: ...


@function_overload
def to_json(net: pandapowerNet, filename: Union[str, TextIO], encryption_key: Union[str, None] = ...,
            indent: Union[int, str, None] = ..., sort_keys: bool = ...) -> None: ...


def to_json(
        net: pandapowerNet,
        filename: Union[str, TextIO, None] = None,
        encryption_key: Union[str, None] = None,
        indent: Union[int, str, None] = 2,
        sort_keys: bool = False,
) -> Union[str, None]:
    """
        Saves a pandapower Network in JSON format. The index columns of all pandas DataFrames will
        be saved in ascending order. net elements which name begins with "_" (internal elements)
        will not be saved. Std types will also not be saved.

        :param pandapowerNet net: The pandapower format network
        :param filename: The absolute or relative path to the output file or a file-like object,
            if 'None' the function returns a json string, default None
        :type filename: str or file
        :param encryption_key: If given, the pandapower network is stored as an encrypted json string, default None
        :type encryption_key: str or None
        :param indent: indentation to use for the json. String or amount of spaces to use, defaut 2
        :type indent: int or str or None
        :param sort_keys: sort dictionaries by key, default False
        :type sort_keys: bool

        :example:
             >>> from pandapower.file_io import to_json
             >>> to_json(net, "example.json")
    """
```

## from_pickle

```python
def from_pickle(filename, convert=True):
    """
    Load a pandapower format Network from pickle file

    :param filename: The absolute or relative path to the input file or file-like object
    :type filename: str or file
    :param bool convert: If True, converts the format of the net loaded from pickle
        from the older version of pandapower to the newer version format, default True

    :return: The pandapower network
    :rtype: pandapowerNet

    :example:
        >>> from pandapower import from_pickle
        >>> net1 = from_pickle(os.path.join("C:", "example_folder", "example1.p")) #absolute path
        >>> net2 = from_pickle("example2.p") #relative path
    """
```

## from_excel

```python
def from_excel(filename, convert=True):
    """
    Load a pandapower network from an Excel file

    :param str filename: The absolute or relative path to the input file.
    :param bool convert: If True, converts the format of the net loaded from Excel from
            the older version of pandapower to the newer version format, default True

    :return: The pandapower network
    :rtype: pandapowerNet

    :example:
        >>> from pandapower import from_excel
        >>> net1 = from_excel(os.path.join("C:", "example_folder", "example1.xlsx"))
        >>> net2 = from_excel("example2.xlsx") #relative path
    """

```

## from_json

```python
def from_json(filename_or_str, convert=True, encryption_key=None, elements_to_deserialize=None,
              keep_serialized_elements=True, add_basic_std_types=False, replace_elements=None,
              empty_dict_like_object=None, ignore_unknown_objects=False):
    """
    Load a pandapower network from a JSON file.
    The index of the returned network is not necessarily in the same order as the original network.
    Index columns of all pandas DataFrames are sorted in ascending order.

    :param filename: The absolute or relative path to the input file or file-like object
    :type filename: str or file
    :param bool convert: If True, converts the format of the net loaded from json
        from the older version of pandapower to the newer version format, default True
    :param encrytion_key: If given, key to decrypt an encrypted pandapower network, default None
    :type encryption_key: str or None
    :param elements_to_deserialize: Deserialize only certain pandapower elements. If None all elements are deserialized,
        default None
    :type elements_to_deserialize: list or None
    :param bool keep_serialized_elements: Keep serialized elements if given. Default: Serialized elements are kept,
        default True
    :param bool add_basic_std_types: Add missing standard-types from pandapower standard type library, default False
    :param replace_elements: Keys are replaced by values found in json string. Both key and value are supposed to be
        strings, default None
    :type replace_elements: dict or None
    :param empty_dict_like_object: If None, the output of pandapower.create_empty_network() is used as an empty element
        to be filled by the data of the json string. Give another dict-like object to start filling that alternative
        object with the json data, default None
    :type empty_dict_like_object: dict or pandapowerNet or None
    :param bool ignore_unknown_objects: If set to True, ignore any objects that cannot be
         deserialized instead of raising an error, default False

    :return: The pandapower network
    :rtype: pandapowerNet

    :example:
        >>> from pandapower.file_io import from_json
        >>> net = pp.from_json("example.json")
    """
```

## from_json_string

```python
def from_json_string(
        json_string,
        convert=False,
        encryption_key=None,
        elements_to_deserialize=None,
        keep_serialized_elements=True,
        add_basic_std_types=False,
        replace_elements=None,
        empty_dict_like_object=None,
        ignore_unknown_objects=False
):
    """
    Load a pandapower network from a JSON string.
    The index of the returned network is not necessarily in the same order as the original network.
    Index columns of all pandas DataFrames are sorted in ascending order.

    :param str json_string: The json string representation of the network
    :param bool convert: If True, converts the format of the net loaded from json_string
        from the older version of pandapower to the newer version format, default False
    :param encryption_key: If given, key to decrypt an encrypted json_string, default None
    :type encryption_key: str or None
    :param elements_to_deserialize: Deserialize only certain pandapower elements. If None all elements are deserialized,
        default None
    :type elements_to_deserialize: list or None
    :param bool keep_serialized_elements: Keep serialized elements if given. Default: Serialized elements are kept,
        default True
    :param bool add_basic_std_types: Add missing standard-types from pandapower standard type library, default False
    :param replace_elements: Keys are replaced by values found in json string.
        Both key and value are supposed to be strings, default None
    :type replace_elements: dict or None
    :param empty_dict_like_object: If None, the output of pandapower.create_empty_network() is used as an empty element
        to be filled by the data of the json string. Give another dict-like object to start filling that alternative
        object with the json data, default None
    :type empty_dict_like_object: dict or pandapowerNet or None
    :param bool ignore_unknown_objects: If set to True, ignore any objects that cannot be deserialized instead of
        raising an error, default False

    :return: The pandapower network
    :rtype: pandapowerNet

    :example:
        >>> from pandapower import from_json_string
        >>> net = from_json_string("{…}")
    """
```

## from_json_dict

```python
def from_json_dict(json_dict):
    """
    Load a pandapower network from a JSON string.
    The index of the returned network is not necessarily in the same order as the original network.
    Index columns of all pandas DataFrames are sorted in ascending order.

    :param dict json_dict: The json object representation of the network

    :return: The pandapower network
    :rtype: pandapowerNet

    :example:
        >>> from pandapower import from_json_dict
        >>> net = from_json_dict(json.loads(json_str))
    """
```

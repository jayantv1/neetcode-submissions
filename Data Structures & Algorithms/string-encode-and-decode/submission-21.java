class Solution {

    public String encode(List<String> strs) {
        if (strs.size() == 0)
            return "";
        StringBuilder result = new StringBuilder();
        for (String str : strs) {
            result.append(str.length()).append("#").append(str);
        }
        return result.toString();
    }

    public List<String> decode(String str) {
        if (str.length() == 0)
            return new ArrayList<>();
        List<String> result = new ArrayList<>();
        String runninStr = new String(str);
        while (true) {
            int hashIndex = runninStr.indexOf("#");
            int length = Integer.valueOf(runninStr.substring(0, hashIndex));
            String subString = runninStr.substring(hashIndex+1, hashIndex+1+length);
            result.add(subString);
            if (hashIndex+1+length < runninStr.length())
                runninStr = runninStr.substring(hashIndex+1+length);
            else
                break;
        }
        return result;
    }
}

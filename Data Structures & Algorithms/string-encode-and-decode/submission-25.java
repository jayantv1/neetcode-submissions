class Solution {

    public String encode(List<String> strs) {
        if (strs == null)
            return null;
        
        StringBuilder encode = new StringBuilder();
        for (String str : strs) {
            encode.append(str.length()+"#"+str);
        }

        return encode.toString();
    }

    public List<String> decode(String str) {
        if (str == null)
            return null;
        
        List<String> result = new ArrayList<>();
        String curr = str;
        int currPos = 0;
        while (curr.length() > 0) {
            int index = curr.indexOf("#");
            int len = 
                Integer.parseInt(curr.substring(currPos, index));
            String word = curr.substring(index+1, index+1+len);
            result.add(word);
            if (index+1+len < curr.length())
                curr = curr.substring(index+1+len);
            else
                break;
        }

        return result;
    }
}

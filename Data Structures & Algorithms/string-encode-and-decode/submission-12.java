class Solution {

    public String encode(List<String> strs) {
        return strs.stream()
            .map(str -> str.length() + "/" + str)
            .collect(java.util.stream.Collectors.joining(""));
    }

    public List<String> decode(String str) {
        System.out.println("str:" + str);
        java.util.List<String> result = new java.util.ArrayList<>();
        while (true) {
            int index = str.indexOf("/");
            if (index < 0)
            	break;
            int length = Integer.valueOf(str.substring(0, index));
            System.out.println("length:" + length);
            String elem = str.substring(index+1, index+1+length);
            result.add(elem);
            System.out.println("elem:" + elem);
            if (index+1+length < str.length())
                str = str.substring(index+1+length);
            else
                break;
        }
        return result;
    }
}

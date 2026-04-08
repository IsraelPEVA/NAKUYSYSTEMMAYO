declare namespace JSX {
  interface IntrinsicElements {
    view: React.DetailedHTMLProps<React.HTMLAttributes<HTMLElement>, HTMLElement>;
    text: React.DetailedHTMLProps<React.HTMLAttributes<HTMLElement>, HTMLElement>;
    textinput: React.DetailedHTMLProps<React.HTMLAttributes<HTMLElement>, HTMLElement>;
    touchableopacity: React.DetailedHTMLProps<React.HTMLAttributes<HTMLElement>, HTMLElement>;
  }
}
declare module 'react-native' {
  export const View: React.ComponentClass<any>;
  export const Text: React.ComponentClass<any>;
  export const TextInput: React.ComponentClass<any>;
  export const TouchableOpacity: React.ComponentClass<any>;
  export const ScrollView: React.ComponentClass<any>;
  export const SafeAreaView: React.ComponentClass<any>;
  export const Pressable: React.ComponentClass<any>;
}

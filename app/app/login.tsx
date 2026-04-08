import { View, Text, TextInput, TouchableOpacity } from 'react-native';
import { useState } from 'react';
import { useRouter } from 'expo-router';
import { useGlobalStore } from '../store/useGlobalStore';
import AsyncStorage from '@react-native-async-storage/async-storage';

declare const alert: (title: string, message: string) => void;

export default function LoginScreen() {
  const [user, setUser] = useState('');
  const [pass, setPass] = useState('');
  const setUsuario = useGlobalStore((state) => state.setUsuario);
  const router = useRouter();

  const login = async () => {
    if (user === 'aram1905' && pass === '1234') {
      await AsyncStorage.setItem('user', user);
      setUsuario(user);
      router.replace('/(tabs)');
    } else {
      alert('Error', 'Credenciales inválidas');
    }
  };

  return (
    <View className="flex-1 bg-[#0d0d0d] p-8 justify-center">
      <Text className="text-white text-2xl font-bold mb-8 text-center">Login</Text>
      <TextInput
        className="bg-[#1a1a1a] p-4 rounded-lg text-white mb-4"
        placeholder="Usuario"
        placeholderTextColor="#666"
        value={user}
        onChangeText={setUser}
        autoCapitalize="none"
      />
      <TextInput
        className="bg-[#1a1a1a] p-4 rounded-lg text-white mb-8"
        placeholder="Contraseña"
        placeholderTextColor="#666"
        value={pass}
        onChangeText={setPass}
        secureTextEntry
      />
      <TouchableOpacity className="bg-[#00e5ff] p-4 rounded-lg" onPress={login}>
        <Text className="text-black font-bold text-center text-lg">Entrar</Text>
      </TouchableOpacity>
    </View>
  );
}


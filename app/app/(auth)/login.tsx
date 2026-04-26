import { View, Text, TextInput, TouchableOpacity, KeyboardAvoidingView, Platform, Image } from 'react-native';
import { useState } from 'react';
import { useRouter } from 'expo-router';
import { useGlobalStore } from '../../store/useGlobalStore';
import { GlassCard } from '../../components/GlassCard';
import { Ionicons } from '@expo/vector-icons';

declare const alert: (title: string, message: string) => void;

export default function LoginScreen() {
  const [user, setUser] = useState('');
  const [pass, setPass] = useState('');
  const { setUsuario, setToken, registrarAccion } = useGlobalStore();
  const router = useRouter();

  const login = async () => {
    try {
      const { API_BASE_URL } = require('../../constants');
      const res = await fetch(`${API_BASE_URL}/auth/login`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ nombre: user, pass }),
      });
      const data = await res.json();
      
      if (data.status === 'ok' && data.token) {
        setToken(data.token);
        setUsuario(data.usuario || user);
        registrarAccion('Inicio de Sesión', 'log-in');
        router.replace('/prototipo');
      } else {
        alert('Error', data.mensaje || 'Credenciales inválidas');
      }
    } catch (e) {
      alert('Error', 'No se pudo conectar al servidor');
    }
  };

  return (
    <KeyboardAvoidingView 
      behavior={Platform.OS === 'ios' ? 'padding' : 'height'}
      className="flex-1 bg-fondo"
    >
      <View className="flex-1 p-8 justify-center">
        <TouchableOpacity 
          onPress={() => router.push('/bienvenida')}
          className="absolute top-12 left-8 w-10 h-10 items-center justify-center bg-white/5 rounded-full"
        >
          <Ionicons name="arrow-back" size={24} color="white" />
        </TouchableOpacity>

        <View className="items-center mb-12">
          <View className="mb-4">
            <Image 
              source={require('../../assets/logo.png')} 
              style={{ width: 100, height: 100 }}
              className="rounded-2xl"
              resizeMode="contain"
            />
          </View>
          <Text className="text-white text-4xl font-bold">Nakuy</Text>
          <Text className="text-gray-400 text-lg">Smart Water System</Text>
        </View>

        <GlassCard className="p-6">
          <Text className="text-white text-xl font-bold mb-6 text-center">Bienvenido</Text>
          
          <View className="mb-4">
            <Text className="text-gray-400 mb-2 ml-1">Usuario</Text>
            <TextInput
              className="bg-white/5 p-4 rounded-xl text-white border border-white/10"
              placeholder="Ej: aram1905"
              placeholderTextColor="#666"
              value={user}
              onChangeText={setUser}
              autoCapitalize="none"
            />
          </View>

          <View className="mb-8">
            <Text className="text-gray-400 mb-2 ml-1">Contraseña</Text>
            <TextInput
              className="bg-white/5 p-4 rounded-xl text-white border border-white/10"
              placeholder="••••••••"
              placeholderTextColor="#666"
              value={pass}
              onChangeText={setPass}
              secureTextEntry
            />
          </View>

          <TouchableOpacity 
            className="bg-primary p-4 rounded-xl shadow-lg shadow-primary/50" 
            onPress={login}
          >
            <Text className="text-black font-bold text-center text-lg">Iniciar Sesión</Text>
          </TouchableOpacity>
        </GlassCard>

        <TouchableOpacity 
          onPress={() => router.push('/registro')}
          className="mt-8 items-center"
        >
          <Text className="text-gray-500">
            ¿No tienes cuenta? <Text className="text-primary font-bold">Regístrate</Text>
          </Text>
        </TouchableOpacity>
      </View>
    </KeyboardAvoidingView>
  );
}


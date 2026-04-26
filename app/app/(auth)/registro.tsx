import { View, Text, TextInput, TouchableOpacity, KeyboardAvoidingView, Platform, ScrollView, Image } from 'react-native';
import { useState } from 'react';
import { useRouter } from 'expo-router';
import { useGlobalStore } from '../../store/useGlobalStore';
import { GlassCard } from '../../components/GlassCard';
import { Ionicons } from '@expo/vector-icons';

export default function RegistroScreen() {
  const [user, setUser] = useState('');
  const [pass, setPass] = useState('');
  const [confirmPass, setConfirmPass] = useState('');
  const [error, setError] = useState('');

  const { setUsuario, pushNotif } = useGlobalStore();
  const router = useRouter();

  const handleRegistro = async () => {
    if (!user || !pass || !confirmPass) {
      setError('Completa todos los campos');
      return;
    }
    if (pass.length < 4) {
      setError('Contraseña muy corta (mín. 4)');
      return;
    }
    if (pass !== confirmPass) {
      setError('Las contraseñas no coinciden');
      return;
    }

    try {
      const { API_BASE_URL } = require('../../constants');
      const res = await fetch(`${API_BASE_URL}/auth/register`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ nombre: user, pass }),
      });
      const data = await res.json();

      if (data.status === 'ok') {
        pushNotif("Bienvenido", `Cuenta creada para ${user}. Inicia sesión ahora.`, "info");
        router.replace('/login');
      } else {
        setError(data.mensaje || 'Error al registrar');
      }
    } catch (e) {
      setError('No se pudo conectar al servidor');
    }
  };

  return (
    <KeyboardAvoidingView
      behavior={Platform.OS === 'ios' ? 'padding' : 'height'}
      className="flex-1 bg-fondo"
    >
      <ScrollView contentContainerStyle={{ flexGrow: 1 }} className="p-8">
        <TouchableOpacity
          onPress={() => router.back()}
          className="mt-8 mb-4 w-10 h-10 items-center justify-center bg-white/5 rounded-full"
        >
          <Ionicons name="arrow-back" size={24} color="white" />
        </TouchableOpacity>

        <View className="items-center mb-8">
          <View className="mb-4">
            <Image 
              source={require('../../assets/logo.png')} 
              style={{ width: 80, height: 80 }}
              className="rounded-2xl"
              resizeMode="contain"
            />
          </View>
          <Text className="text-white text-3xl font-bold">Crear Cuenta</Text>
          <Text className="text-gray-400">Únete al sistema Nakuy</Text>
        </View>

        <GlassCard className="p-6">
          <View className="mb-4">
            <Text className="text-gray-400 mb-2 ml-1">Nombre de usuario</Text>
            <View className="flex-row items-center bg-white/5 rounded-xl border border-white/10 px-4">
              <Ionicons name="person-outline" size={20} color="#666" />
              <TextInput
                className="flex-1 p-4 text-white"
                placeholder="Ej: nuevo_usuario"
                placeholderTextColor="#666"
                value={user}
                onChangeText={(t) => { setUser(t); setError(''); }}
                autoCapitalize="none"
              />
            </View>
          </View>

          <View className="mb-4">
            <Text className="text-gray-400 mb-2 ml-1">Contraseña</Text>
            <View className="flex-row items-center bg-white/5 rounded-xl border border-white/10 px-4">
              <Ionicons name="lock-closed-outline" size={20} color="#666" />
              <TextInput
                className="flex-1 p-4 text-white"
                placeholder="••••••••"
                placeholderTextColor="#666"
                value={pass}
                onChangeText={(t) => { setPass(t); setError(''); }}
                secureTextEntry
              />
            </View>
          </View>

          <View className="mb-6">
            <Text className="text-gray-400 mb-2 ml-1">Confirmar contraseña</Text>
            <View className="flex-row items-center bg-white/5 rounded-xl border border-white/10 px-4">
              <Ionicons name="shield-checkmark-outline" size={20} color="#666" />
              <TextInput
                className="flex-1 p-4 text-white"
                placeholder="••••••••"
                placeholderTextColor="#666"
                value={confirmPass}
                onChangeText={(t) => { setConfirmPass(t); setError(''); }}
                secureTextEntry
              />
            </View>
          </View>

          {error ? (
            <Text className="text-rojo text-center mb-4 font-medium">{error}</Text>
          ) : null}

          <TouchableOpacity
            className="bg-verde p-4 rounded-xl shadow-lg shadow-verde/30"
            onPress={handleRegistro}
          >
            <Text className="text-black font-bold text-center text-lg">Registrarme</Text>
          </TouchableOpacity>
        </GlassCard>

        <TouchableOpacity
          onPress={() => router.push('/login')}
          className="mt-8 items-center"
        >
          <Text className="text-gray-500">
            ¿Ya tienes cuenta? <Text className="text-primary font-bold">Inicia Sesión</Text>
          </Text>
        </TouchableOpacity>
      </ScrollView>
    </KeyboardAvoidingView>
  );
}
